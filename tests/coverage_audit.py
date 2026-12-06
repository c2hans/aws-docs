#!/usr/bin/env python3
"""
Coverage audit for the AWS docs mirror (live network test, not a unit test).

Answers "what does sitemap-based discovery miss?" from three angles:

  guides   Every English, non-SDK guide sitemap in sitemap_index.xml, and
           whether the mirror holds any page under that guide's prefix.
  links    Every docs.aws.amazon.com/*.html link inside mirrored pages whose
           target is not in the mirror. A sample is probed live: a page that
           serves a .md export is a real page the sitemaps never listed.
  roots    Top-level docs.aws.amazon.com/<x>/ directories referenced by links
           that the sitemap index has no guide for at all.

Usage (from the repo root):
  python3 tests/coverage_audit.py --out tests/audit_out [--probe 400]

Writes JSON/TXT reports into --out; prints a summary.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))
from scripts import sync_aws_docs as sync  # noqa: E402



def local_pages(list_file: Path | None) -> set[str]:
    """Relative paths (no 'docs/' prefix, '.md' suffix) of mirrored pages."""
    if list_file and list_file.exists():
        return {l.strip() for l in list_file.read_text().splitlines() if l.strip()}
    return {p.relative_to(sync.DOCS_DIR).as_posix() for p in sync.DOCS_DIR.rglob("*.md")}


def url_to_rel(url: str) -> str | None:
    p = urlparse(url)
    if p.netloc != "docs.aws.amazon.com" or not p.path.endswith(".html"):
        return None
    return p.path.lstrip("/")[:-5] + ".md"


def guide_prefix(sitemap_url: str) -> str:
    path = urlparse(sitemap_url).path.lstrip("/")
    return path.rsplit("/", 1)[0] + "/" if "/" in path else ""


def audit_guides(local: set[str], timeout: float) -> dict:
    _, all_locs = sync.fetch_xml_locs(sync.SITEMAP_INDEX, timeout)
    english = [l for l in all_locs if sync.is_english(l)]
    selected = sorted({l for l in english if not sync.is_sdk_reference(l)})
    # Map each selected guide to its prefix and count local files under it.
    prefix_counts: Counter = Counter()
    prefixes = {g: guide_prefix(g) for g in selected}
    prefix_set = set(prefixes.values())
    for rel in local:
        parts = rel.split("/")
        for i in range(1, len(parts)):
            pre = "/".join(parts[:i]) + "/"
            if pre in prefix_set:
                prefix_counts[pre] += 1
    empty = [g for g in selected if prefix_counts[prefixes[g]] == 0]
    odd = [g for g in all_locs if not g.endswith("sitemap.xml")]
    return {
        "index_total": len(all_locs),
        "english": len(english),
        "selected_after_sdk_filter": len(selected),
        "guides_with_no_local_pages": empty,
        "non_standard_sitemap_urls": odd,
        "selected": selected,
    }


def audit_discovery(selected: list[str], local: set[str], timeout: float, workers: int) -> dict:
    """Run the sync script's own discover_pages over every selected sitemap and
    diff the result against the mirror."""
    def one(gs):
        try:
            return gs, sync.discover_pages(gs, timeout), None
        except sync.RetiredSitemap as e:
            return gs, [], f"retired: {e}"
        except Exception as e:  # noqa: BLE001
            return gs, [], f"ERROR {type(e).__name__}: {e}"

    with ThreadPoolExecutor(workers) as pool:
        results = list(pool.map(one, selected))
    discovered: dict[str, str] = {}
    problems = {}
    raw_weird: list[str] = []
    for gs, pages, err in results:
        if err:
            problems[gs] = err
        for p in pages:
            if "//" in urlparse(p).path:
                raw_weird.append(p)
            try:
                rel = sync.url_to_local_path(p).relative_to(sync.DOCS_DIR).as_posix()
            except sync.SyncError as e:
                problems[p] = f"unmappable: {e}"
                continue
            discovered[rel] = p
    not_mirrored = sorted(set(discovered) - local)
    not_discovered = sorted(local - set(discovered))
    return {
        "discovered_pages": len(discovered),
        "discovered_not_in_mirror": [discovered[r] for r in not_mirrored],
        "mirror_not_in_discovery": not_discovered,
        "urls_with_double_slash": raw_weird,
        "sitemap_problems": problems,
    }


def extract_links(local: set[str]) -> dict[str, set[str]]:
    """target rel path -> set of source rel paths, for links to non-mirrored pages."""
    missing: dict[str, set[str]] = defaultdict(set)
    for rel in local:
        src = sync.DOCS_DIR / rel
        try:
            text = src.read_text(errors="replace")
        except OSError:
            continue
        base = f"{sync.BASE}/{rel[:-3]}.html"
        for target in sync.extract_doc_links(text, base):
            trel = url_to_rel(target)
            if trel and trel not in local and sync.is_english(target):
                missing[trel].add(rel)
    return missing


def probe(rel: str, timeout: float) -> dict:
    url = f"{sync.BASE}/{rel[:-3]}.html"
    md = url[:-5] + ".md"
    out = {"rel": rel, "url": url}
    try:
        r = sync.session().get(md, timeout=timeout, allow_redirects=False)
        out["md_status"] = r.status_code
        out["md_ct"] = r.headers.get("Content-Type", "")
        if r.status_code == 200 and "markdown" in out["md_ct"]:
            out["verdict"] = "LIVE_MD_NOT_IN_MIRROR"
            return out
        h = sync.session().get(url, timeout=timeout, allow_redirects=False)
        out["html_status"] = h.status_code
        out["html_location"] = h.headers.get("Location")
        if h.is_redirect:
            out["verdict"] = "redirect"
        elif h.status_code == 200:
            out["verdict"] = "LIVE_HTML_ONLY"
        else:
            out["verdict"] = f"dead_{h.status_code}"
    except Exception as e:  # noqa: BLE001
        out["verdict"] = f"error: {e}"
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(REPO_ROOT / "tests/audit_out"))
    ap.add_argument("--local-list", default=None, help="precomputed list of docs/*.md rel paths")
    ap.add_argument("--probe", type=int, default=300, help="how many missing link targets to probe live")
    ap.add_argument("--timeout", type=float, default=20)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--no-discovery", action="store_true", help="skip walking every guide sitemap")
    ap.add_argument("--no-links", action="store_true", help="skip the in-page link audit")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    local = local_pages(Path(args.local_list) if args.local_list else None)
    print(f"local pages: {len(local)}", file=sys.stderr)

    g = audit_guides(local, args.timeout)
    (out / "guides.json").write_text(json.dumps(g, indent=1))
    print(
        f"sitemap index: {g['index_total']} total, {g['english']} english, "
        f"{g['selected_after_sdk_filter']} selected; "
        f"{len(g['guides_with_no_local_pages'])} selected guides have NO local pages",
        file=sys.stderr,
    )

    if not args.no_discovery:
        d = audit_discovery(g["selected"], local, args.timeout, args.workers)
        (out / "discovery.json").write_text(json.dumps(d, indent=1))
        errs = {k: v for k, v in d["sitemap_problems"].items() if not v.startswith("retired")}
        print(
            f"discovery: {d['discovered_pages']} pages; "
            f"{len(d['discovered_not_in_mirror'])} discovered but not mirrored; "
            f"{len(d['mirror_not_in_discovery'])} mirrored but no longer discovered; "
            f"{len(d['urls_with_double_slash'])} URLs with '//'; "
            f"{len(d['sitemap_problems']) - len(errs)} retired sitemaps; {len(errs)} errors",
            file=sys.stderr,
        )
        for k, v in list(errs.items())[:20]:
            print(f"  {k}: {v}", file=sys.stderr)
    if args.no_links:
        return 0

    missing = extract_links(local)
    (out / "missing_link_targets.txt").write_text(
        "\n".join(f"{len(v)}\t{k}\t{sorted(v)[0]}" for k, v in sorted(missing.items(), key=lambda kv: -len(kv[1])))
    )
    # Top-level roots that links reach but no selected guide covers.
    guide_roots = {guide_prefix(s).split("/")[0] for s in g["selected"]}
    root_counts = Counter(k.split("/")[0] for k in missing)
    uncovered_roots = {r: c for r, c in root_counts.items() if r not in guide_roots}
    print(f"link targets not in mirror: {len(missing)} "
          f"(under {len(root_counts)} top-level dirs; {len(uncovered_roots)} dirs have no guide sitemap)",
          file=sys.stderr)

    rnd = random.Random(args.seed)
    sample = rnd.sample(sorted(missing), min(args.probe, len(missing)))
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(lambda r: probe(r, args.timeout), sample))
    for r in results:
        r["referenced_by"] = len(missing[r["rel"]])
        r["sdk_reference"] = sync.is_sdk_reference(r["url"])
    (out / "probe.json").write_text(json.dumps(results, indent=1))
    verdicts = Counter(r["verdict"] if not r["verdict"].startswith("error") else "error" for r in results)
    print(f"probe of {len(results)} missing targets: {dict(verdicts)}", file=sys.stderr)
    real = [r for r in results if r["verdict"] in {"LIVE_MD_NOT_IN_MIRROR", "LIVE_HTML_ONLY"}]
    est = len(missing) * len(real) / max(1, len(results))
    print(f"=> estimated real pages missing from mirror: ~{est:.0f}", file=sys.stderr)
    for r in real[:40]:
        print(f"  {r['verdict']:24} sdk={r['sdk_reference']!s:5} {r['url']}", file=sys.stderr)
    (out / "uncovered_roots.json").write_text(json.dumps(uncovered_roots, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
