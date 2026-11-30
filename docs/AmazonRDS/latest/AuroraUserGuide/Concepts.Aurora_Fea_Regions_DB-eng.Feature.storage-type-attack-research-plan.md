# Amazon Aurora Cluster Storage Configuration (Aurora Standard vs Aurora I/O-Optimized) — Attack Research Plan

Source of leads: `Concepts.Aurora_Fea_Regions_DB-eng.Feature.storage-type.html` (the region/engine support matrix) + `Aurora.Overview.StorageReliability.html#aurora-storage-type` (the feature definition) + `Aurora.Modifying.html#Aurora.Modifying.Settings`, and the control-plane API reference for the actions that carry the `StorageType` parameter (`API_ModifyDBCluster`, `API_CreateDBCluster`, `API_RestoreDBClusterFromSnapshot`, `API_RestoreDBClusterToPointInTime`, `API_RestoreDBClusterFromS3`), plus the RDS IAM reference `list_rds.md`. Offline mirror: `/work/aws-docs/docs/AmazonRDS/latest/` and `/work/aws-docs/docs/service-authorization/latest/reference/`. **Status: documentation-derived hypotheses only; nothing tested against a live account.**

Built with `security-questionbuilder`. Companion to the broader `AmazonAurora-attack-research-plan.md` and to `Concepts.DBInstanceClass-attack-research-plan.md` — this plan is scoped to the **storage-*configuration* surface**: the `aurora` ↔ `aurora-iopt1` choice, the APIs that set it, its billing/rate-limit/availability behavior, and its interaction with snapshots, KMS, and cross-account sharing. The physical **cluster-volume (Grover) storage fleet** and the **local NVMe / tiered-cache** surface are covered elsewhere and are cross-referenced, not re-derived, here.

---

## 0. How to use this document
- Each lead: **Claim → Mechanism (doc evidence) → Confirm/Refute oracle → Preconditions → Cost → Severity → Stop condition.** Work in priority order; look left and right for adjacent bugs.
- This surface is a **control-plane configuration enum** (`StorageType`), not an API with role-ARN/URL/token/parser inputs, so the SSRF / injection / prompt-injection / deserialization lenses are **null** (recorded in §8). The live leads cluster on: **(1) a missing IAM condition key → ungated cost/posture control; (2) action-family parity of the 30-day cooldown; (3) cross-account snapshot-share + KMS-on-restore; (4) availability (forced restart) and billing asymmetry.**
- **HARD STOP:** the moment evidence shows an identity/credential/ARN/account belonging to AWS's own service plane (the Grover storage fleet, the shared I/O-Optimized billing/capacity control plane), stop, preserve evidence, flag for AWS-Security disclosure. The storage subsystem itself is **AWS-managed, shared-responsibility-line infrastructure** — calibrate scope carefully (see §7).

---

## 1. Pentest Objectives (boundary-breach goals as concrete outcomes)
1. **Prove a principal can choose/flip the Aurora storage configuration with no IAM-enforceable constraint** — i.e. demonstrate that no policy/SCP can allow `ModifyDBCluster`/`Create*`/`Restore*` while denying the expensive `aurora-iopt1`, because **no `rds:StorageType` condition key exists**.
2. **Bypass the documented "switch to I/O-Optimized once every 30 days" rate limit** — via a restore/create path that sets `StorageType=aurora-iopt1` without the `StorageTypeNotAvailableFault` check, or a snapshot→restore round-trip that resets the per-cluster cooldown.
3. **Reach another account's / another tenant's snapshot data or KMS key** through the shared-snapshot → `RestoreDBClusterFromSnapshot`(+`StorageType`,+`KmsKeyId`) path, or re-key a shared encrypted snapshot via `CopyDBClusterSnapshot`.
4. **Inflict billing or availability damage via a storage-type change** — economic-DoS by flipping a cluster to `aurora-iopt1`; trap a cluster in a costly state using the 30-day asymmetry; or force an outage/engine-restart on an Optimized-Reads (NVMe) Aurora PostgreSQL cluster by switching storage type.
5. **Find a divergence** between the published region/engine-version support matrix and the control-plane API (`DescribeOrderableDBInstanceOptions` / `DescribeDBClusters`), or between the "no downtime for non-NVMe" promise and the mechanism that enforces it.

---

## 2. Components, Assets, and Design

**What it is.** "Cluster storage configuration" is a per-DB-cluster attribute with two values exposed through the single `StorageType` string parameter:
- **`aurora`** (Aurora Standard) — pay for storage + usage **plus** a per-1M-request I/O charge.
- **`aurora-iopt1`** (Aurora I/O-Optimized) — higher instance & storage price, **no** I/O charge; cost-effective when I/O ≥ ~25% of Aurora spend.

**Customer-facing interface.** No dedicated API/endpoint — `StorageType` is a *parameter* on standard RDS control-plane SigV4 actions:
- **Set at create:** `CreateDBCluster`, `RestoreDBClusterFromSnapshot`, `RestoreDBClusterToPointInTime`, `RestoreDBClusterFromS3` (all: `aurora | aurora-iopt1`, Required: No, Default `aurora`).
- **Change in place:** `ModifyDBCluster` (`--storage-type`). Scope of apply = **the entire DB cluster**.
- **Read:** `DescribeDBClusters` → `DBCluster.StorageType`; console/CLI `describe-db-clusters`.
- **Not applicable:** `CreateBlueGreenDeployment.TargetStorageType` explicitly "doesn't apply to Amazon Aurora blue/green deployments."

**Documented behavioral rules (the enforcement claims to attack):**
- Standard → I/O-Optimized: **once every 30 days** per cluster. Violation → `StorageTypeNotAvailableFault` ("…isn't available, because you modified the DB cluster to use this storage type less than one month ago"), documented **only on `ModifyDBCluster`**.
- I/O-Optimized → Standard: **any time.**
- **No downtime** for non-NVMe instances (incl. all Serverless v2) on switch; **engine restart / brief downtime** for NVMe-based instances. `Aurora.Modifying`: "Changing the storage type of an Aurora PostgreSQL DB cluster with **Optimized Reads instance classes causes an outage**" (the NVMe classes — see `Concepts.DBInstanceClass-attack-research-plan.md`).
- Version/region support (target page): I/O-Optimized needs Aurora MySQL ≥ 3.03.1 (and ≥ 8.4.7) or Aurora PostgreSQL ≥ 13.10/14.7/15.2/16.1/17.4/18.3; Standard = all versions, all Regions.

**Accounts / tenancy.** Customer account owns the cluster; the **cluster volume (Grover) and the I/O-Optimized billing/capacity plane are AWS-managed**. Cross-account exposure appears only through **snapshot sharing** (`ModifyDBClusterSnapshotAttribute` → `restore` attribute → other account IDs or `all`) feeding `RestoreDBClusterFromSnapshot`, and through **org-level Cost Optimization Hub** recommendations (`AuroraDbClusterStorageConfiguration.storageType`).

```
                      ┌─────────────────────────────────────────────┐
  IAM principal  ───► │ RDS control plane (SigV4)                    │
  (rds:ModifyDBCluster│   StorageType ∈ {aurora, aurora-iopt1}       │
   / Create* / Restore*)   30-day cooldown check  ◄── ONLY on ModifyDBCluster?
                      │   NO rds:StorageType condition key           │
                      └───────────────┬─────────────────────────────┘
                                      │ applies to "entire DB cluster"
                                      ▼
   snapshot share          ┌──────────────────────┐     KMS CMK (per cluster)
   (cross-acct / all) ───► │ Cluster volume (Grover,│◄── encryption at rest
   RestoreDBClusterFrom    │ AWS-managed, 3-AZ)     │     (storage-type change
   Snapshot(+StorageType,  └──────────────────────┘      must preserve key binding)
   +KmsKeyId)
```

---

## 3. Trust-Boundary Map

| From (actor / zone) | To (resource / zone) | Crossing mechanism | **Breach oracle** |
|---|---|---|---|
| Low-priv IAM principal w/ `rds:ModifyDBCluster` | Cluster cost/posture (storage config) | `ModifyDBCluster StorageType` | A `Deny` that *should* stop the expensive `aurora-iopt1` cannot be written — **any successful set of `aurora-iopt1` under a policy that omits it, with no condition key able to block it, confirms the ungated-control gap.** |
| Customer (own cluster) | AWS I/O-Optimized billing/capacity plane | restore/create path setting `aurora-iopt1` | **Obtaining `aurora-iopt1` on a cluster < 30 days after a prior switch, via any path that skips `StorageTypeNotAvailableFault`, breaks the documented rate limit.** |
| Account B (snapshot recipient) | Account A's snapshot data / KMS key | `ModifyDBClusterSnapshotAttribute`(share) → `RestoreDBClusterFromSnapshot` | **Restoring/reading a snapshot not shared to B, reading an encrypted snapshot without a grant on A's CMK, or an in-flight restore completing after the share is revoked, is a cross-account breach.** |
| Any account | A snapshot shared `all` (public) | public `restore` attribute | **A *public* encrypted snapshot (docs say this must be refused) or recovery of real data from a public snapshot = breach.** |
| Attacker-controlled KMS key | Restored cluster | `RestoreDBClusterFromSnapshot KmsKeyId` | **Re-keying a shared snapshot under a key the restorer controls, decoupled from the source CMK policy, is a key-binding breach (Lens H).** |
| Co-tenant on shared Grover fleet | Another tenant's cluster volume | storage-type change triggering reprovision/tiered-cache placement | **Reading another tenant's bytes after a storage-type change = HARD STOP, service-plane breach.** (Mostly out of scope — §7.) |

---

## 4. API / Interface Inventory

| Name | Method | New/Existing | Mutating | Internet-callable | Functionality (re: StorageType) | Authorized callers | Notes |
|---|---|---|---|---|---|---|---|
| `ModifyDBCluster` | SigV4 | Existing | **Yes** | Yes | In-place switch `aurora`↔`aurora-iopt1` | `rds:ModifyDBCluster` on `cluster` | **Only** path documenting `StorageTypeNotAvailableFault` (30-day). No `rds:StorageType` cond key. |
| `CreateDBCluster` | SigV4 | Existing | Yes | Yes | Set `StorageType` at create | `rds:CreateDBCluster` | Default `aurora`. |
| `RestoreDBClusterFromSnapshot` | SigV4 | Existing | Yes | Yes | Set `StorageType` + `KmsKeyId` on restore | `rds:RestoreDBClusterFromSnapshot` | Consumes shared snapshots. **No `StorageTypeNotAvailableFault` documented.** |
| `RestoreDBClusterToPointInTime` | SigV4 | Existing | Yes | Yes | Set `StorageType` on PITR restore | `rds:RestoreDBClusterToPointInTime` | Same — no cooldown fault documented. |
| `RestoreDBClusterFromS3` | SigV4 | Existing | Yes | Yes | Set `StorageType` on S3 import | `rds:RestoreDBClusterFromS3` | Aurora only; no cooldown fault. |
| `ModifyDBClusterSnapshotAttribute` | SigV4 | Existing | Yes | Yes | Share snapshot (`restore` → acct ids / `all`) | `rds:ModifyDBClusterSnapshotAttribute` | Cross-account seam feeding the restore paths. |
| `CopyDBClusterSnapshot` | SigV4 | Existing | Yes | Yes | Copy (re-key) shared encrypted snapshot | `rds:CopyDBClusterSnapshot` | Cross-region/-account; KMS re-key. |
| `DescribeDBClusters` | SigV4 | Existing | No | Yes | Read `DBCluster.StorageType` | `rds:DescribeDBClusters` | Posture read. |
| `CostOptimizationHub` `AuroraDbClusterStorageConfiguration` | SigV4 | Existing | No | Yes | Org-level storage-type *recommendation* | COH reader | Cross-account recommendation surface (minor). |

**Condition-key universe (from `list_rds.md`) for the create/modify/restore cluster actions:** `aws:RequestTag/*`, `aws:ResourceTag/*`, `aws:TagKeys`, `rds:cluster-tag/*`, `rds:req-tag/*`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`. **There is no `rds:StorageType` (nor any Aurora storage-configuration) condition key — the storage *configuration* is not expressible in IAM.** (Lead #1.)

---

## 5. Recommended Areas of Focus (one block per firing lens, priority order)

> NOTE: §5 AREA 1 (ungated-control) is finalized below. AREAS 2–N are populated from the two deep-dive passes (cross-account snapshot/KMS; cooldown-parity/billing/global-DB) — merged after those complete.

### AREA 1 — No `rds:StorageType` condition key → storage configuration is ungateable by IAM/SCP (Lens S / U / R) — TOP, AWS-owned
**Background.** `StorageType` on Aurora clusters toggles a materially different *billing model* (`aurora-iopt1` raises instance+storage price, removes I/O charges) and, on Optimized-Reads clusters, a different *data-placement/availability posture*. Every neighbouring storage knob is IAM-expressible — `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Piops` all exist as condition keys.
**Security Concern.** The RDS IAM reference exposes **no `rds:StorageType` condition key** (verified across `CreateDBCluster`, `ModifyDBCluster`, `RestoreDBClusterFromSnapshot` rows in `list_rds.md`). A security/cost team therefore **cannot** author a policy or SCP that permits cluster modification while pinning or forbidding `aurora-iopt1`. The only lever is allow/deny the entire action.
**High-level Test Scenarios (falsifiable):**
- **Claim:** A role granted `rds:ModifyDBCluster` with a `Condition` attempting to pin storage type is *not* actually constrained. → **Mechanism:** absence of the key in `list_rds.md`. → **Oracle:** `iam:SimulateCustomPolicy` with a `Condition` on `rds:StorageType` returns `implicitDeny`/key-ignored, and a live-equivalent `modify-db-cluster --storage-type aurora-iopt1` is *allowed* under a policy intending to forbid it. → **Severity-if-true:** Low–Informational, **AWS-owned** (missing control surface), reportable as a hardening gap (`aws-security`, Tier-2-style — the customer cannot fix it themselves).
- **Claim:** The same gap lets an over-broad intra-account principal silently flip a cluster's billing model. → see AREA (billing/economic-DoS) from the deep-dive pass.
**Doc evidence:** `/work/aws-docs/docs/service-authorization/latest/reference/list_rds.md` (ModifyDBCluster / CreateDBCluster / Restore* condition-key rows). Also note: `rds:StorageEncrypted` *does* exist but is **not wired to the `cluster*` resource type on `RestoreDBClusterFromSnapshot`/`RestoreDBClusterToPointInTime`** (those rows carry only tag keys + `rds:DatabaseClass`/`rds:Piops`/`rds:StorageSize`/`rds:VpcNetworkingEnabled`), so you cannot even force "restore only encrypted" there. **Severity-if-true:** Low/Informational (AWS-owned enforceability gap; file for parity with `rds:Piops`/`rds:StorageSize`). **Stop condition:** the simulate/CLI pair settles it; do not enumerate further clusters.

### AREA 2 — Cross-account snapshot share → restore: free `StorageType`/`KmsKeyId` choice + the encrypted-public-share guard (Lens A / AA / H) — only genuinely cross-account surface
**Background.** The sole path by which the storage-type feature touches another account is snapshot sharing: `ModifyDBClusterSnapshotAttribute` sets the `restore` attribute to a list of account IDs or `all` (public); the recipient calls `RestoreDBClusterFromSnapshot` and independently chooses `StorageType` (`aurora`|`aurora-iopt1`) and `KmsKeyId`, with no documented tie to the source cluster's configuration.
**Security Concern.** A *public* (`all`) share exposes the full dataset to any account in the partition via restore — the storage-type/KMS freedom is documented, intended flexibility, but the **public-exposure of the underlying snapshot is the real risk**. Separately, three doc pages assert encrypted snapshots **cannot** be shared `all`, nor shared at all if encrypted with the account's default/AWS-managed key — this guard *must* be an API-level hard rule, not a console-only UX check, and its Errors list does **not** name the specific fault, which is itself a minor gap.
**High-level Test Scenarios (falsifiable):**
- **Claim:** An *unencrypted* snapshot shared `all` is restorable by any account, which freely sets `aurora-iopt1` + its own CMK. → **Mechanism:** `API_ModifyDBClusterSnapshotAttribute.md` L9 (`all` = "copied or restored by all AWS accounts"); `API_RestoreDBClusterFromSnapshot.md` L346-353 (`StorageType` unconstrained), L235-243 (`KmsKeyId` free for an unencrypted source). → **Oracle:** from an unrelated account, `restore-db-cluster-from-snapshot --storage-type aurora-iopt1 --kms-key-id <own CMK>` on the public snapshot succeeds. → **Severity:** the public-data-exposure = **High** (cross-tenant); the storage-type/KMS freedom itself = Low (documented). Requires owner to have shared `all` (a misconfiguration oracle, like a public S3 bucket).
- **Claim (hardening-verify, HIGH if broken):** The encrypted-snapshot `all`-share guard can be bypassed by calling the raw API. → **Mechanism:** `API_ModifyDBClusterSnapshotAttribute.md` L14; `share-encrypted-snapshot.html`; `Overview.Encryption.html`. → **Oracle:** `modify-db-cluster-snapshot-attribute --attribute-name restore --values-to-add all` on an encrypted snapshot **must** be rejected; any acceptance = **Critical** (public CMK-backed data). → This is a live-phase verification, not a documentation break.
**Doc evidence:** as cited. **Severity-if-true:** High (public data exposure) / Critical (if the encrypted-public guard breaks). **Stop condition:** the moment a restore yields readable cross-account data, confirm existence and stop; if evidence implicates AWS's own fleet identity, HARD STOP.

### AREA 3 — Revocation-during-restore / mid-copy race (Lens H / AA) — highest-value *unconfirmed* in-scope lead
**Background.** `Overview.Encryption.html` explicitly documents that a **KMS grant created at cluster/restore time persists for the cluster's lifetime** — "Revoking the calling principal's access to the KMS key does not affect a running database." The **snapshot-share** analogue is *silent*: no page states what happens if the owner removes the `restore` attribute (or revokes the KMS grant) while a recipient's `RestoreDBClusterFromSnapshot`/`CopyDBClusterSnapshot` is already in flight.
**Security Concern.** If revocation does not synchronously terminate an in-flight cross-account restore/copy, "unshare" is not a real kill-switch — an attacker who started a copy/restore before the owner noticed can still land a full, independently-keyed copy of the data in their own account.
**High-level Test Scenarios:**
- **Claim:** Revoking the `restore` share (or the KMS grant) mid-restore still lets the recipient's copy/restore reach `available`. → **Mechanism:** documented grant-persistence for KMS (`Overview.Encryption.html`); documentation *gap* for share-attribute revocation (`API_ModifyDBClusterSnapshotAttribute.md` Errors L62-72 silent). → **Oracle:** start a large cross-account `CopyDBClusterSnapshot`, immediately `--values-to-remove <acct>`; check whether the target copy still completes. → **Severity:** Med–High (stale authorization / KMS-context persistence — "revoke" that doesn't revoke).
**Doc evidence:** as cited. **Severity-if-true:** Med–High. **Stop condition:** confirm whether the in-flight op completes post-revoke; do not re-run beyond one confirmation. **Status: doc-gap — confirm behavior before relying on it.**

### AREA 4 — Cooldown-bypass via action-family parity (Lens X / U / P) — AWS-owned rate-limit at the wrong layer
**Background.** Standard→I/O-Optimized is throttled to once/30-days per cluster, enforced **only** on `ModifyDBCluster` (`StorageTypeNotAvailableFault`). All four create/restore paths accept `StorageType=aurora-iopt1` and document **no** such fault.
**Security Concern.** The limit is tracked as a `ModifyDBCluster`-only, per-`DbClusterResourceId` counter. A new cluster from snapshot/PITR/S3-restore/create starts with a fresh counter, so a customer can obtain I/O-Optimized on a logically-continuous dataset without waiting, or round-trip (switch→Standard→snapshot→restore as I/O-Optimized) to reset it. The limit almost certainly protects **AWS-side billing/capacity re-provisioning churn**, not the customer.
**High-level Test Scenarios:**
- **Claim:** `RestoreDBClusterFromSnapshot`/`RestoreDBClusterToPointInTime` with `StorageType=aurora-iopt1` succeeds within 30 days of a prior switch where `ModifyDBCluster` would raise `StorageTypeNotAvailableFault`. → **Mechanism:** fault present only in `API_ModifyDBCluster.md` L572; absent from `API_RestoreDBClusterFromSnapshot.md`/`...ToPointInTime.md`/`...FromS3.md`/`API_CreateDBCluster.md` (only `StorageTypeNotSupported` appears there). → **Oracle:** switch a cluster to I/O-Optimized then back to Standard; within the window, restore a snapshot of it as `aurora-iopt1` — succeeds without the fault. → **Severity:** Low/Informational, **AWS-owned** (rate-limit implemented action-side, not lineage-side); no customer harm, so file as a hardening note.
**Doc evidence:** as cited. **Severity-if-true:** Low/Informational. **Stop condition:** one successful restore settles it.

### AREA 5 — Economic-DoS, 30-day "trap", and NVMe/Optimized-Reads forced outage (Lens L / S) — intra-account, scope-gated
**Background.** Because no `rds:StorageType` key exists (AREA 1), any principal holding `rds:ModifyDBCluster` can flip billing posture; the 30-day asymmetry (instant →Standard, throttled →I/O-Optimized) lets an actor "trap" a cluster in Standard for 30 days; and on **NVMe / Optimized-Reads (Aurora PostgreSQL)** classes a switch **causes an outage** (engine restart).
**Security Concern.** An over-broad intra-account role scoped by instance/tag but not storage type can (a) silently raise the bill, (b) deny a legitimate quick revert to I/O-Optimized for 30 days, (c) force repeated restarts via the unthrottled I/O-Optimized→Standard direction on NVMe clusters.
**High-level Test Scenarios:**
- **Claim:** A role with `rds:ModifyDBCluster` but no cost oversight flips a cluster to `aurora-iopt1` / forces an outage on an Optimized-Reads cluster. → **Mechanism:** `Aurora.Overview.StorageReliability.md` (billing + NVMe restart); `Aurora.Modifying.md` L229 ("Changing the storage type of an Aurora PostgreSQL DB cluster with Optimized Reads instance classes causes an outage"). → **Oracle:** under such a role, `modify-db-cluster --storage-type aurora-iopt1` succeeds / an Optimized-Reads cluster reboots on switch (event stream). → **Severity:** **Low** — intra-account; an actor with `ModifyDBCluster` already has strictly worse options (stop/delete/failover). Bounded by the existing grant. The *reportable* part is the AREA-1 missing condition key, not this downstream effect.
**Doc evidence:** as cited. **Severity-if-true:** Low (intra-account footgun). **Stop condition:** demonstrate once; do not loop restarts against a real cluster.

### AREA 6 — Aurora Global Database storage-type divergence (Lens U / consistency) — doc gap
**Background.** `CreateGlobalCluster` has **no `StorageType` parameter**; each member cluster is created by an independent `CreateDBCluster`, and no doc requires members to match. Primary=`aurora-iopt1` with secondary=`aurora` appears to be a legal state.
**Security Concern.** A failover/promotion could surface a secondary with different I/O economics than the operator assumed — a billing/operational-consistency surprise, not a security boundary break.
**High-level Test Scenarios:**
- **Claim:** A global cluster can hold divergent member `StorageType`. → **Mechanism:** `API_CreateGlobalCluster.md` (no `StorageType`); `aurora-global-database.configuration.requirements.md` (no matching constraint). → **Oracle:** create primary `aurora-iopt1`, secondary with `StorageType=aurora`; `DescribeDBClusters` shows divergent values. → **Severity:** Low/Informational — file as a doc-completeness gap (page should state whether divergence is supported and its failover behavior).
**Doc evidence:** as cited. **Severity-if-true:** Low/Informational. **Stop condition:** one divergent pair confirms it.

### AREA 7 — Doc-vs-API integrity: support matrix, `CopyDBClusterSnapshot` storage-type inheritance, KMS re-key semantics (Lens U / H) — Informational
**Background.** The target page is the only documented source for the I/O-Optimized region/engine-version floors; `DescribeOrderableDBInstanceOptions` does **not** return a `StorageType` field, so the gate is not directly queryable. `CopyDBClusterSnapshot` has **no `StorageType` request parameter** and never states whether storage type is inherited across a copy. Cross-account copy **mandates** the copier's own `KmsKeyId` (a *good* isolation property — copier always owns the key; source CMK exposure bounded to `kms:CreateGrant`/`Decrypt`).
**High-level Test Scenarios:**
- **Claim:** The published version floors diverge from what `CreateDBCluster` actually accepts for `aurora-iopt1`. → **Oracle:** for an engine version at/just-below the documented floor, test whether `CreateDBCluster --storage-type aurora-iopt1` is accepted; compare to the table. → **Severity:** Informational (doc-vs-API capability inconsistency).
- **Claim:** `StorageType` silently changes across `CopyDBClusterSnapshot`. → **Oracle:** copy an `aurora-iopt1` cluster's snapshot (same account) and read `DBClusterSnapshot.StorageType`. → **Severity:** Informational / Low (doc gap; no billing-arbitrage evidence).
**Doc evidence:** `Concepts.Aurora_Fea_Regions_DB-eng.Feature.storage-type.md`; `API_CopyDBClusterSnapshot.md` L57; `API_DescribeOrderableDBInstanceOptions`. **Severity-if-true:** Informational/Low. **Stop condition:** one comparison each.

> **Land-grab footnote (Lens EE/AA, Low):** `ModifyDBClusterSnapshotAttribute` documents no existence/ownership validation of the 12-digit account IDs in `ValuesToAdd` (Errors list has only NotFound/State/Quota faults). Pre-sharing to an unclaimed account ID is a standard AWS resource-sharing behavior (same as S3/AMI), not storage-type-specific — note, don't hunt.

---

## 6. Threat Model Test Objectives

| Threat / Test Case | Component | Documented mitigation to attack |
|---|---|---|
| Set `aurora-iopt1` under a policy meant to forbid it | `ModifyDBCluster`/`Create*`/`Restore*` | (none — no `rds:StorageType` key) |
| Obtain I/O-Optimized < 30 days after a switch | restore/create paths vs `ModifyDBCluster` | `StorageTypeNotAvailableFault` (ModifyDBCluster only) |
| Restore/read a snapshot not shared to me | `ModifyDBClusterSnapshotAttribute` → `RestoreDBClusterFromSnapshot` | share-attribute ACL |
| Re-key / read a shared encrypted snapshot without source-CMK grant | `CopyDBClusterSnapshot` / restore `KmsKeyId` | KMS key policy + grant; "encrypted snapshots can't be public" |
| Economic-DoS by flipping a cluster to `aurora-iopt1` | `ModifyDBCluster` | (none IAM-expressible) |
| Force outage on Optimized-Reads PG cluster via storage-type change | `ModifyDBCluster` + NVMe class | documented as an expected outage (not prevented) |
| Global-DB primary/secondary storage-type divergence | `CreateGlobalCluster` / secondary cluster | (to confirm) |
| Support-matrix cell vs control-plane API mismatch | target page vs `DescribeOrderableDBInstanceOptions` | published matrix |

<!-- MERGE-POINT: extend table with deep-dive oracles -->

---

## 7. Out-of-Scope Risk Categories (state confidently)
- **The Grover cluster-volume storage fleet, its 3-AZ replication, physical SSDs, and the I/O-Optimized billing/capacity control plane** — AWS-managed, shared-responsibility line. Reading another tenant's cluster-volume bytes is a **HARD STOP**, not an in-scope test.
- **Local NVMe / tiered-cache data-at-rest and cross-tenant remanence** — belongs to `Concepts.DBInstanceClass-attack-research-plan.md` (Optimized Reads classes). A storage-type change only *enables tiered cache* on I/O-Optimized; the NVMe surface is tested there, not re-derived here.
- **Single-tenant self-DoS / self-inflicted cost** — a customer running up their own bill or restarting their own cluster is a footgun, not a vuln, **except** insofar as AWS provides no condition key to let an org prevent it (that narrow enforceability gap is AREA 1, in scope at Low).
- **Product/feature-parity gaps** — e.g. Aurora MySQL lacking tiered cache, or a version not supporting I/O-Optimized — are product decisions, not vulns.
- **Pricing correctness / billing-amount disputes** — out of scope; only *authorization/rate-limit* behavior of the switch is in scope.

---

## 8. Null Hypotheses / Doc Gaps (lenses checked and why they don't fire)
- **Lens G (SSRF)** — N/A. `StorageType` is an enum; no URL/URI/host/location field on any of the carrying APIs. Checked `API_ModifyDBCluster`, `API_CreateDBCluster`, `API_RestoreDBClusterFromSnapshot/FromS3/ToPointInTime` parameter lists. (`RestoreDBClusterFromS3` takes an S3 bucket, but that is the broader S3-import surface, not the storage-type feature.)
- **Lens F / deserialization / memory-safety** — N/A for the storage-type enum itself; no parser/translation layer takes `StorageType`.
- **Lens K (prompt injection)** — N/A. No LLM/agent in this path.
- **Lens B/C (PassRole / credential vending)** — N/A to the storage-type parameter; no role ARN / session-policy input on the switch. (`KmsKeyId` on restore is covered under Lens H, not B/C.)
- **Lens N (namespace migration)** — N/A. No dual-ARN/legacy namespace for this attribute.
- **Blue/Green (Lens X variant)** — **explicit null with evidence:** `API_CreateBlueGreenDeployment.TargetStorageType` "doesn't apply to Amazon Aurora blue/green deployments" (`API_CreateBlueGreenDeployment.md` L97-108); its valid values (`gp2|gp3|io1|io2`) don't even include `aurora`/`aurora-iopt1`. Aurora storage config cannot be flipped via a green deployment.
- **Global-level storage-type enforcement** — **null with evidence:** `API_CreateGlobalCluster.md` (full file) has no `StorageType` parameter; storage type is purely a per-`DBCluster` attribute — which is *why* member divergence (AREA 6) is plausible rather than design-blocked.
- **Cooldown gate on create/restore paths** — **null with evidence:** full Errors-section search of `API_CreateDBCluster/RestoreDBClusterFromSnapshot/...ToPointInTime/...FromS3.md` shows only `StorageTypeNotSupported` (version/engine compat), never `StorageTypeNotAvailableFault` — confirming AREA 4's parity gap.
- **`rds:StorageType` condition key exists somewhere** — **null with evidence:** full grep of `list_rds.md` for `rds:Storage*` returns only `rds:StorageEncrypted` and `rds:StorageSize`; no storage-*configuration* key anywhere (confirms AREA 1).
- **Serverless v2 is exempt from the storage-type concept** — **null with evidence:** `aurora-serverless-v2.how-it-works.md` ("Aurora serverless and storage") — storage "works the same whether…serverless or provisioned"; `StorageType` fully applies; the only serverless nuance is reboot-free switching (non-NVMe).
- **`CopyDBClusterSnapshot` can encrypt an unencrypted snapshot / reuse a source-region key cross-region** — **both null with evidence:** `Overview.Encryption.html` Limitations ("You can't encrypt an unencrypted Aurora DB cluster snapshot by copying it") and `USER_CopySnapshot.html` ("KMS keys are specific to the AWS Region"). Cross-account copy *mandates* the copier's own CMK (a good isolation property, not a bug).
- **Mirror staleness** — **ruled out for the two primary pages:** live fetches of `Aurora.Overview.StorageReliability.html` and `API_ModifyDBCluster.html` were byte-consistent with the local mirror on every clause checked (30-day wording, NVMe wording, `StorageTypeNotAvailableFault` text). (Note: the target `...storage-type.html/.md` fetched thin — the substantive content lives at `Aurora.Overview.StorageReliability.html#aurora-storage-type`.)
- **Doc-gaps carried for the hunter:** (a) the exact enforcement *scope* of the 30-day cooldown (per-`DbClusterResourceId` vs lineage vs account) — AREA 4; (b) revocation-during-restore behavior for snapshot shares — AREA 3; (c) whether `StorageType` is inherited across `CopyDBClusterSnapshot` — AREA 7; (d) whether Global DB members may hold divergent storage types and the failover behavior — AREA 6.

---

## Priority summary (fire order)
1. **AREA 2 (encrypted-public-share guard)** — the one path that is **Critical if broken** (public CMK-backed data); cheap live-API verification. The unencrypted-public-share restore is High (cross-tenant data exposure) but gated on an owner misconfiguration.
2. **AREA 3 (revocation-during-restore race)** — highest-value *unconfirmed* in-scope lead; Med–High if "unshare" doesn't kill an in-flight copy/restore. Doc-gap — confirm behavior first.
3. **AREA 1 (missing `rds:StorageType` condition key)** — settle instantly with `SimulateCustomPolicy` + grep; AWS-owned Low/Informational but certain and reportable (parity with `rds:Piops`/`rds:StorageSize`).
4. **AREA 4 (cooldown parity)** — restore/create paths bypass the 30-day `StorageTypeNotAvailableFault`; Low/Informational, AWS-owned rate-limit-at-wrong-layer.
5. **AREA 5 (economic-DoS / 30-day trap / NVMe forced-outage)** — intra-account, Low, bounded by the existing `ModifyDBCluster` grant.
6. **AREA 6 + AREA 7 (global-DB divergence; doc-vs-API support-matrix & copy/KMS integrity)** — Informational/Low; file as doc-completeness gaps.

**Reportable-to-AWS set (owner = AWS, customer can't fix):** AREA 1 (no `rds:StorageType` key; `rds:StorageEncrypted` not wired to cluster-restore) and AREA 4 (cooldown action-parity) — both Low/Informational hardening gaps. AREA 2's encrypted-public-share guard and AREA 3's revocation race escalate to High–Critical **only if live testing shows the documented boundary does not hold** — until then they are verification leads, not findings.
