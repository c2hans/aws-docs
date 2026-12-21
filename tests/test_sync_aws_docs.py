import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import sync_aws_docs as sync


class UrlMappingTests(unittest.TestCase):
    def test_maps_html_url_to_markdown_path(self):
        path = sync.url_to_local_path(
            "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html"
        )
        self.assertEqual(
            path,
            sync.DOCS_DIR / "AWSEC2/latest/UserGuide/concepts.md",
        )

    def test_rejects_traversal_and_query_collisions(self):
        unsafe = [
            "https://docs.aws.amazon.com/%2e%2e/scripts/x.html",
            "https://docs.aws.amazon.com/AWSEC2/page.html?version=1",
            "http://docs.aws.amazon.com/AWSEC2/page.html",
            "https://example.com/AWSEC2/page.html",
        ]
        for url in unsafe:
            with self.subTest(url=url), self.assertRaises(sync.SyncError):
                sync.url_to_local_path(url)


class DiscoveryTests(unittest.TestCase):
    def test_recursively_walks_nested_sitemap_indexes(self):
        responses = {
            "https://docs.aws.amazon.com/root.xml": (
                "sitemapindex",
                ["https://docs.aws.amazon.com/child.xml"],
            ),
            "https://docs.aws.amazon.com/child.xml": (
                "sitemapindex",
                ["https://docs.aws.amazon.com/pages.xml"],
            ),
            "https://docs.aws.amazon.com/pages.xml": (
                "urlset",
                ["https://docs.aws.amazon.com/guide/page.html"],
            ),
        }
        with mock.patch.object(sync, "fetch_xml_locs", side_effect=lambda u, _: responses[u]):
            pages = sync.discover_pages("https://docs.aws.amazon.com/root.xml", 1)
        self.assertEqual(pages, ["https://docs.aws.amazon.com/guide/page.html"])

    def test_empty_guide_sitemap_is_retired(self):
        with mock.patch.object(sync, "fetch_xml_locs", return_value=("urlset", [])):
            with self.assertRaises(sync.RetiredSitemap):
                sync.discover_pages("https://docs.aws.amazon.com/root.xml", 1)

    def test_skips_retired_child_sitemap(self):
        def fetch(url, _):
            if url.endswith("gone.xml"):
                raise sync.RetiredSitemap("gone")
            if url.endswith("root.xml"):
                return "sitemapindex", [
                    "https://docs.aws.amazon.com/gone.xml",
                    "https://docs.aws.amazon.com/pages.xml",
                ]
            return "urlset", ["https://docs.aws.amazon.com/guide/page.html"]

        with mock.patch.object(sync, "fetch_xml_locs", side_effect=fetch):
            pages = sync.discover_pages("https://docs.aws.amazon.com/root.xml", 1)
        self.assertEqual(pages, ["https://docs.aws.amazon.com/guide/page.html"])

    def test_rejects_sitemap_cycles(self):
        response = ("sitemapindex", ["https://docs.aws.amazon.com/root.xml"])
        with mock.patch.object(sync, "fetch_xml_locs", return_value=response):
            with self.assertRaises(sync.SyncError):
                sync.discover_pages("https://docs.aws.amazon.com/root.xml", 1)


def fake_response(status=200, body=b"", content_type="text/xml", location=None):
    resp = mock.Mock(status_code=status, content=body)
    resp.headers = {"Content-Type": content_type}
    if location:
        resp.headers["Location"] = location
    resp.is_redirect = location is not None
    if status >= 400:
        resp.raise_for_status.side_effect = sync.requests.HTTPError(str(status))
    return resp


class FetchXmlLocsTests(unittest.TestCase):
    URL = "https://docs.aws.amazon.com/guide/sitemap.xml"

    def fetch(self, *responses):
        fake_session = mock.Mock()
        fake_session.get.side_effect = list(responses)
        with mock.patch.object(sync, "session", return_value=fake_session):
            return sync.fetch_xml_locs(self.URL, 1), fake_session

    def test_accepts_https_namespace(self):
        body = (
            b'<urlset xmlns="https://www.sitemaps.org/schemas/sitemap/0.9">'
            b"<url><loc>https://docs.aws.amazon.com/guide/a.html</loc></url></urlset>"
        )
        (tag, locs), _ = self.fetch(fake_response(body=body))
        self.assertEqual((tag, locs), ("urlset", ["https://docs.aws.amazon.com/guide/a.html"]))

    def test_off_site_redirect_is_retired_without_fetching_it(self):
        fake_session = mock.Mock()
        fake_session.get.return_value = fake_response(
            301, location="https://aws.amazon.com/solutions/"
        )
        with (
            mock.patch.object(sync, "session", return_value=fake_session),
            self.assertRaises(sync.RetiredSitemap),
        ):
            sync.fetch_xml_locs(self.URL, 1)
        fake_session.get.assert_called_once()

    def test_redirect_to_html_landing_page_is_retired(self):
        with self.assertRaises(sync.RetiredSitemap):
            self.fetch(
                fake_response(301, location="https://docs.aws.amazon.com/other/"),
                fake_response(body=b"<!DOCTYPE html>", content_type="text/html"),
            )

    def test_redirect_to_missing_page_is_retired(self):
        with self.assertRaises(sync.RetiredSitemap):
            self.fetch(
                fake_response(301, location="/other/welcome.html"),
                fake_response(404, content_type="text/html"),
            )

    def test_redirect_to_single_page_guide(self):
        (tag, locs), _ = self.fetch(
            fake_response(301, location="http://docs.aws.amazon.com:443/other/page.html"),
            fake_response(body=b"<html/>", content_type="text/html"),
        )
        self.assertEqual((tag, locs), ("urlset", ["https://docs.aws.amazon.com/other/page.html"]))

    def test_server_error_is_not_retired(self):
        with self.assertRaises(sync.requests.HTTPError):
            self.fetch(fake_response(503))

    def test_unredirected_malformed_xml_is_not_retired(self):
        with self.assertRaises(sync.ElementTree.ParseError):
            self.fetch(fake_response(body=b"<html"))


class AutoCommitTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        sync.run_git(["init", "-q"], self.root)
        self.manifest = sync.Manifest(self.root / "manifest.json")

    def tearDown(self):
        self.tmp.cleanup()

    def test_returns_leftover_pages_from_uncommitted_sync_in_new_directory(self):
        path = self.root / "docs/new-guide/latest/page.md"
        path.parent.mkdir(parents=True)
        path.write_text("content\n")
        self.manifest.data["https://docs.aws.amazon.com/new-guide/latest/page.html"] = {
            "sha256": sync.sha256("content\n"),
            "local_path": "docs/new-guide/latest/page.md",
        }
        leftovers = sync.require_clean_auto_commit(self.root, self.manifest)
        self.assertEqual(leftovers, [path])

    def test_rejects_hand_edited_docs(self):
        path = self.root / "docs/guide/page.md"
        path.parent.mkdir(parents=True)
        path.write_text("hand edit\n")
        with self.assertRaises(sync.SyncError):
            sync.require_clean_auto_commit(self.root, self.manifest)


class ManifestTests(unittest.TestCase):
    def test_non_object_manifest_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "manifest.json"
            path.write_text("[]")
            self.assertEqual(sync.Manifest(path).data, {})

    def test_dry_run_does_not_write_file_or_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "docs"
            manifest = sync.Manifest(root / "manifest.json")
            url = "https://docs.aws.amazon.com/guide/page.html"
            result = sync.FetchResult(
                url,
                docs / "guide/page.md",
                "new content\n",
                "md",
                etag="etag",
            )
            with (
                mock.patch.object(sync, "DOCS_DIR", docs),
                mock.patch.object(sync, "REPO_ROOT", root),
                mock.patch.object(sync, "fetch_page", return_value=result),
            ):
                kind, _ = sync.process_url(url, 1, manifest, True, False)
            self.assertEqual(kind, "written")
            self.assertFalse(result.local_path.exists())
            self.assertEqual(manifest.data, {})

    def test_no_cache_ignores_validator_without_clearing_other_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "docs"
            manifest = sync.Manifest(root / "manifest.json")
            manifest.data["https://docs.aws.amazon.com/other.html"] = {"etag": "keep"}
            url = "https://docs.aws.amazon.com/guide/page.html"
            result = sync.FetchResult(
                url,
                docs / "guide/page.md",
                "content\n",
                "md",
                etag="new",
            )
            with (
                mock.patch.object(sync, "DOCS_DIR", docs),
                mock.patch.object(sync, "REPO_ROOT", root),
                mock.patch.object(sync, "fetch_page", return_value=result) as fetch,
            ):
                sync.process_url(url, 1, manifest, False, True)
            fetch.assert_called_once_with(url, 1, None)
            self.assertIn("https://docs.aws.amazon.com/other.html", manifest.data)

    def test_stale_cleanup_preserves_locally_modified_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "docs"
            path = docs / "guide/page.md"
            path.parent.mkdir(parents=True)
            path.write_text("locally modified\n")
            url = "https://docs.aws.amazon.com/guide/page.html"
            manifest = sync.Manifest(root / "manifest.json")
            manifest.data[url] = {"sha256": sync.sha256("old content\n")}
            failed_git = mock.Mock(returncode=1, stdout="", stderr="")
            with (
                mock.patch.object(sync, "DOCS_DIR", docs),
                mock.patch.object(sync, "REPO_ROOT", root),
                mock.patch.object(sync, "run_git", return_value=failed_git),
            ):
                removed, errors = sync.remove_stale_pages(
                    manifest, set(), False, lambda _: True
                )
            self.assertEqual(removed, [])
            self.assertEqual(len(errors), 1)
            self.assertTrue(path.exists())
            self.assertIn(url, manifest.data)

    def test_stale_cleanup_deletes_manifest_verified_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            docs = root / "docs"
            path = docs / "guide/page.md"
            path.parent.mkdir(parents=True)
            path.write_text("old content\n")
            url = "https://docs.aws.amazon.com/guide/page.html"
            manifest = sync.Manifest(root / "manifest.json")
            manifest.data[url] = {"sha256": sync.sha256(path.read_text())}
            with (
                mock.patch.object(sync, "DOCS_DIR", docs),
                mock.patch.object(sync, "REPO_ROOT", root),
            ):
                removed, errors = sync.remove_stale_pages(
                    manifest, set(), False, lambda _: True
                )
            self.assertEqual(removed, [path])
            self.assertEqual(errors, [])
            self.assertFalse(path.exists())
            self.assertNotIn(url, manifest.data)


def page_response(status=200, text="", content_type="text/html", url=None,
                  location=None, history=()):
    resp = mock.Mock(status_code=status, text=text, url=url, history=list(history))
    resp.headers = {"Content-Type": content_type}
    if location:
        resp.headers["Location"] = location
    resp.is_redirect = location is not None
    return resp


class MissingExportTests(unittest.TestCase):
    """fetch_page when <page>.md does not serve markdown."""

    URL = "https://docs.aws.amazon.com/guide/latest/ug/page.html"
    MD = "https://docs.aws.amazon.com/guide/latest/ug/page.md"

    def fetch(self, md_resp, html_resp):
        responses = {self.MD: md_resp, self.URL: html_resp}
        fake = mock.Mock()
        fake.get.side_effect = lambda u, **kw: responses[u]
        with mock.patch.object(sync, "session", return_value=fake), mock.patch.object(
            sync.time, "sleep"
        ):
            result = sync.fetch_page(self.URL, 1, None)
        # The HTML page must be fetched without following redirects, so a
        # moved page is seen as the redirect it is.
        html_calls = [c for c in fake.get.call_args_list if c.args[0] == self.URL]
        self.assertTrue(html_calls)
        self.assertFalse(html_calls[0].kwargs["allow_redirects"])
        return result

    def test_md_redirecting_to_offsite_refresh_stub_is_offsite(self):
        # freertos/embedded-csdk lib-ref: .md 302s to the .html, a doxygen stub.
        stub = '<meta content="0; url=\'https://aws.github.io/x.html\'" http-equiv="refresh"/>'
        md = page_response(200, stub, url=self.URL, history=[mock.Mock()])
        result = self.fetch(md, page_response(200, stub, url=self.URL))
        self.assertEqual(result.source, "offsite")

    def test_moved_page_is_redirect_with_canonical_target(self):
        md = page_response(404, url="https://docs.aws.amazon.com/new/latest/ug/page.md",
                           history=[mock.Mock()])
        html = page_response(301, location="https://docs.aws.amazon.com/new/latest/ug/page.html#x")
        result = self.fetch(md, html)
        self.assertEqual(result.source, "redirect")
        self.assertEqual(result.target, "https://docs.aws.amazon.com/new/latest/ug/page.html")

    def test_relative_redirect_is_resolved(self):
        result = self.fetch(page_response(404, url=self.MD),
                            page_response(301, location="/other/latest/ug/p.html"))
        self.assertEqual(result.target, "https://docs.aws.amazon.com/other/latest/ug/p.html")

    def test_html_redirecting_off_site_is_offsite(self):
        result = self.fetch(page_response(404, url=self.MD),
                            page_response(301, location="https://aws.amazon.com/x/"))
        self.assertEqual(result.source, "offsite")

    def test_redirect_to_directory_has_no_page_target(self):
        result = self.fetch(page_response(404, url=self.MD),
                            page_response(301, location="https://docs.aws.amazon.com/guide/"))
        self.assertEqual((result.source, result.target), ("redirect", None))

    def test_md_alias_of_another_export_is_redirect(self):
        # Sitemap lists "x.html.html"; AWS 302s x.html.md to x.md.
        url = "https://docs.aws.amazon.com/guide/latest/ug/x.html.html"
        md = page_response(404, url="https://docs.aws.amazon.com/guide/latest/ug/x.md",
                           history=[mock.Mock()])
        fake = mock.Mock()
        fake.get.side_effect = [md, page_response(200, "<html>real page</html>")]
        with mock.patch.object(sync, "session", return_value=fake):
            result = sync.fetch_page(url, 1, None)
        self.assertEqual(result.source, "redirect")
        self.assertEqual(result.target, "https://docs.aws.amazon.com/guide/latest/ug/x.html")

    def test_html_page_without_export_is_still_an_error(self):
        result = self.fetch(page_response(404, url=self.MD),
                            page_response(200, "<html>content</html>"))
        self.assertEqual(result.source, "error")

    def test_dead_page_is_gone(self):
        result = self.fetch(page_response(404, url=self.MD), page_response(404))
        self.assertEqual(result.source, "gone")

    def test_html_403_is_blocked(self):
        # Reached only after the .md was non-403; the HTML probe's own 403 is
        # retried (with backoff) and, still 403, finally reported as blocked.
        result = self.fetch(page_response(404, url=self.MD), page_response(403))
        self.assertEqual(result.source, "blocked")

    def test_md_403_is_blocked_without_fetching_html(self):
        # A persistent 403 on the .md is retried RATE_LIMIT_MAX_RETRIES times
        # and only then reported as blocked; the HTML page is never fetched.
        fake = mock.Mock()
        fake.get.return_value = page_response(403, url=self.MD)
        with mock.patch.object(sync, "session", return_value=fake), mock.patch.object(
            sync.time, "sleep"
        ):
            result = sync.fetch_page(self.URL, 1, None)
        self.assertEqual(result.source, "blocked")
        self.assertEqual({c.args[0] for c in fake.get.call_args_list}, {self.MD})
        self.assertEqual(fake.get.call_count, sync.RATE_LIMIT_MAX_RETRIES + 1)


class LinkExtractionTests(unittest.TestCase):
    PAGE = "https://docs.aws.amazon.com/lambda/latest/dg/with-msk.html"

    def test_extracts_and_canonicalizes_doc_links(self):
        md = (
            "[a](with-kafka.md) [b](./sub/page.md#frag) [c](../api/API_X.html)\n"
            "[d](https://docs.aws.amazon.com/IAM/latest/UserGuide/x.html?y=1#z)\n"
            "[e](http://docs.aws.amazon.com:443/s3/latest/u/y.html)\n"
            '[f](<https://docs.aws.amazon.com/g/latest/u/t.html> "title")\n'
            "[skip1](#anchor) [skip2](https://aws.amazon.com/x.html) "
            "[skip3](https://docs.aws.amazon.com/outposts/latest/userguide/x.htm) "
            "[skip4](https://docs.aws.amazon.com/lambda/) [skip5](mailto:a@b.c)"
        )
        self.assertEqual(
            sync.extract_doc_links(md, self.PAGE),
            {
                "https://docs.aws.amazon.com/lambda/latest/dg/with-kafka.html",
                "https://docs.aws.amazon.com/lambda/latest/dg/sub/page.html",
                "https://docs.aws.amazon.com/lambda/latest/api/API_X.html",
                "https://docs.aws.amazon.com/IAM/latest/UserGuide/x.html",
                "https://docs.aws.amazon.com/s3/latest/u/y.html",
                "https://docs.aws.amazon.com/g/latest/u/t.html",
            },
        )

    def test_dedupe_destinations_prefers_clean_url(self):
        urls = [
            "https://docs.aws.amazon.com//solutions/x//index.html",
            "https://docs.aws.amazon.com/solutions/x/index.html",
            "https://docs.aws.amazon.com/other/a.html",
        ]
        self.assertEqual(
            sync.dedupe_destinations(urls),
            ["https://docs.aws.amazon.com/other/a.html",
             "https://docs.aws.amazon.com/solutions/x/index.html"],
        )

    def test_process_url_records_links_and_redirect_targets(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = sync.Manifest(root / "m.json")
            links = {}
            page = "https://docs.aws.amazon.com/g/latest/u/a.html"
            moved = "https://docs.aws.amazon.com/g/latest/u/old.html"
            results = {
                page: sync.FetchResult(page, root / "docs/g/latest/u/a.md", "[x](b.md)\n", "md"),
                moved: sync.FetchResult(moved, root / "docs/g/latest/u/old.md", None, "redirect",
                                        target="https://docs.aws.amazon.com/n/latest/u/old.html"),
            }
            with (
                mock.patch.object(sync, "DOCS_DIR", root / "docs"),
                mock.patch.object(sync, "REPO_ROOT", root),
                mock.patch.object(sync, "fetch_page", side_effect=lambda u, *_: results[u]),
            ):
                self.assertEqual(sync.process_url(page, 1, manifest, True, False, links)[0], "written")
                self.assertEqual(sync.process_url(moved, 1, manifest, True, False, links)[0], "redirect")
            self.assertEqual(links[page], {"https://docs.aws.amazon.com/g/latest/u/b.html"})
            self.assertEqual(links[moved], {"https://docs.aws.amazon.com/n/latest/u/old.html"})


class FollowLinksRunTests(unittest.TestCase):
    """run_sync end to end (dry run) with discovery and fetching mocked."""

    B = "https://docs.aws.amazon.com"

    def run_sync(self, pages, follow=True):
        def fetch(url, timeout, cache):
            path = sync.url_to_local_path(url)
            if url in pages:
                kind, payload = pages[url]
                if kind == "md":
                    return sync.FetchResult(url, path, payload, "md")
                return sync.FetchResult(url, path, None, kind, error=kind, target=payload)
            return sync.FetchResult(url, path, None, "gone", error="404")

        args = mock.Mock(
            dry_run=True, commit=False, all_locales=False, include_sdk_references=False,
            guide_filter=None, max_sitemaps=None, limit=None, timeout=1, workers=2,
            no_cache=False, follow_links=follow, follow_rounds=5, push=False,
        )
        with tempfile.TemporaryDirectory() as tmp, (
            mock.patch.object(sync, "DOCS_DIR", Path(tmp) / "docs")), (
            mock.patch.object(sync, "REPO_ROOT", Path(tmp))), (
            mock.patch.object(sync, "MANIFEST_PATH", Path(tmp) / "m.json")), (
            mock.patch.object(sync, "discover_guide_sitemaps", return_value=["s"])), (
            mock.patch.object(sync, "discover_pages",
                              return_value=[f"{self.B}/g/latest/u/index.html",
                                            f"{self.B}/g/latest/u/old.html"])), (
            mock.patch.object(sync, "fetch_page", side_effect=fetch)) as fetched, (
            mock.patch("sys.stderr")
        ):
            rc = sync.run_sync(args)
        return rc, {c.args[0] for c in fetched.call_args_list}

    def test_follows_links_within_known_dirs_and_redirect_targets(self):
        B = self.B
        pages = {
            f"{B}/g/latest/u/index.html": ("md",
                "[a](a.md) [b](https://docs.aws.amazon.com/other/latest/x/p.html) "
                "[c](https://docs.aws.amazon.com/cli/latest/reference/s3/ls.html)"),
            f"{B}/g/latest/u/a.html": ("md", "[deep](deeper.md) [back](index.md)"),
            f"{B}/g/latest/u/deeper.html": ("md", "end"),
            f"{B}/g/latest/u/old.html": ("redirect", f"{B}/newhome/latest/u/old.html"),
            f"{B}/newhome/latest/u/old.html": ("md", "moved here"),
        }
        rc, fetched = self.run_sync(pages)
        self.assertEqual(rc, 0)
        self.assertEqual(fetched, set(pages))  # nothing outside g/latest/u or SDK refs

    def test_no_follow_links_fetches_only_sitemap_pages(self):
        pages = {f"{self.B}/g/latest/u/index.html": ("md", "[a](a.md)")}
        rc, fetched = self.run_sync(pages, follow=False)
        self.assertEqual(fetched, {f"{self.B}/g/latest/u/index.html",
                                   f"{self.B}/g/latest/u/old.html"})

    def test_failed_linked_page_does_not_fail_run(self):
        B = self.B
        pages = {
            f"{B}/g/latest/u/index.html": ("md", "[a](broken.md)"),
            f"{B}/g/latest/u/broken.html": ("error", None),
        }
        rc, fetched = self.run_sync(pages)
        self.assertIn(f"{B}/g/latest/u/broken.html", fetched)
        self.assertEqual(rc, 0)


class RateLimitTests(unittest.TestCase):
    """HTTP 403 (CloudFront throttling) is waited out and retried, not fatal."""

    URL = "https://docs.aws.amazon.com/g/latest/ug/p.html"
    MD = "https://docs.aws.amazon.com/g/latest/ug/p.md"

    def test_retry_after_seconds_parses_delta_date_and_absent(self):
        resp = mock.Mock()
        resp.headers = {"Retry-After": "12"}
        self.assertEqual(sync.retry_after_seconds(resp), 12.0)
        resp.headers = {}
        self.assertIsNone(sync.retry_after_seconds(resp))
        resp.headers = {"Retry-After": "Wed, 21 Oct 2099 07:28:00 GMT"}
        self.assertGreater(sync.retry_after_seconds(resp), 0)
        resp.headers = {"Retry-After": "not-a-date"}
        self.assertIsNone(sync.retry_after_seconds(resp))

    def test_403_is_retried_with_backoff_then_succeeds(self):
        ok = page_response(200, "# doc", content_type="text/markdown", url=self.MD)
        responses = [
            page_response(403, url=self.MD),
            page_response(403, url=self.MD),
            ok,
        ]
        fake = mock.Mock()
        fake.get.side_effect = responses
        with mock.patch.object(sync, "session", return_value=fake), mock.patch.object(
            sync.time, "sleep"
        ) as slept:
            result = sync.fetch_page(self.URL, 1, None)
        self.assertEqual(result.source, "md")
        self.assertEqual(fake.get.call_count, 3)
        self.assertEqual(slept.call_count, 2)  # waited before each retry

    def test_retry_after_header_controls_the_wait(self):
        throttled = page_response(403, url=self.MD)
        throttled.headers["Retry-After"] = "7"
        responses = [
            throttled,
            page_response(200, "# doc", content_type="text/markdown", url=self.MD),
        ]
        fake = mock.Mock()
        fake.get.side_effect = responses
        waits = []
        with mock.patch.object(sync, "session", return_value=fake), mock.patch.object(
            sync.time, "sleep", side_effect=waits.append
        ):
            result = sync.fetch_page(self.URL, 1, None)
        self.assertEqual(result.source, "md")
        self.assertEqual(len(waits), 1)
        self.assertGreaterEqual(waits[0], 7.0)  # server's Retry-After honoured

    def test_persistent_403_eventually_reported_blocked(self):
        fake = mock.Mock()
        fake.get.return_value = page_response(403, url=self.MD)
        with mock.patch.object(sync, "session", return_value=fake), mock.patch.object(
            sync.time, "sleep"
        ):
            result = sync.fetch_page(self.URL, 1, None)
        self.assertEqual(result.source, "blocked")


if __name__ == "__main__":
    unittest.main()
