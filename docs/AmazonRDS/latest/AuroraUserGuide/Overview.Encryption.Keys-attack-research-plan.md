# Amazon Aurora — AWS KMS Key Management (encryption keys) — Attack Research Plan

**Source of leads:**
- Primary: https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.Encryption.Keys.html (mirror: `Overview.Encryption.Keys.md`)
- Parent: https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Overview.Encryption.html
- Sharing/copy: `aurora-share-snapshot.html`, `share-encrypted-snapshot.html`, `USER_CopyDBClusterSnapshot.CrossAccount.html`, `USER_CopyDBClusterSnapshot.Encrypted.CrossRegion.html`
- IAM artifact: `AuroraMySQL.Integrating.Authorizing.IAM.KMSCreatePolicy.html`
- Cross-refs: RDS Service Authorization Reference (`list_amazonrds.html`); AWS KMS Developer Guide (`grants.html`, `policy-evaluation.html`, `key-policies.html`, `key-policy-default.html`, `policy-conditions.html`).

**Status:** documentation-derived hypotheses only. Nothing has been tested against a live account. Online and offline mirror cross-checked — no drift found between them for any cited page.

---

## 0. How to use this document

- Each lead is: **Claim → Mechanism (doc evidence) → Confirm/Refute oracle → Preconditions → Cost → Severity → Stop condition.** Work in priority order (Section 5 is ordered). Look left and right for adjacent bugs.
- **HARD STOP (service-plane line):** This page is almost entirely about AWS KMS, EBS and the RDS/Aurora managed control plane — i.e. AWS's own service plane. The moment any probe returns an identity, credential, grant, ARN, or key material belonging to **AWS's own fleet / the KMS service principal / the EBS-on-behalf-of-RDS principal**, STOP, preserve evidence, and flag for AWS-Security disclosure. Do **not** attempt to read AWS-owned key material, the internal RDS grant's operating principal, or the storage (Grover) plane.
- **Out of scope by construction:** the cryptographic correctness of KMS/EBS envelope encryption, AWS-owned-key internals, the shared Aurora/Grover storage fleet, and IMDS on managed hosts. These belong to AWS and are the shared-responsibility line, not findings.
- Most leads here are **governance / condition-key / documented-guarantee-vs-enforcement** shapes. Several are *customer footguns* (out of scope as findings) and are marked as such; the ones that survive are either **cross-account** effects or **AWS-authored-artifact / doc-integrity** defects.

---

## 1. Pentest Objectives (boundary-breach goals, stated as outcomes)

1. **Cross-account availability dependency:** Prove that the *source* account of a shared encrypted snapshot retains a unilateral, un-notified kill-switch over a *consumer* account's running cluster (disable the CMK → consumer cluster → `inaccessible-encryption-credentials` terminal).
2. **Revocation-completeness break:** Prove that the documented "kill switch" an admin reaches for (a key-policy `Deny` against the creating principal, or revoking that principal's KMS access) does **not** stop a running cluster from decrypting — only an explicit `RevokeGrant` does.
3. **Orphaned-grant persistence / grant-quota DoS:** Determine whether the per-cluster KMS grant is retired on `DeleteDBCluster`; if not, prove stale grants accumulate on a shared CMK toward the 50,000-grant/key limit.
4. **Guardrail inertness:** Prove that the intended scoping controls the docs point at (`kms:ViaService`, `kms:EncryptionContext:aws:rds:dbc-id`) do **not** durably bind the key to the cluster for its lifetime, and that **no `rds:`-side condition key exists** to centrally restrict *which* CMK a principal may use.
5. **Metadata leak:** Confirm that the source account's CloudTrail/KMS logs disclose the consumer account's cluster resource-ID and EBS volume-IDs via the encryption context.
6. **AWS-authored IAM artifact audit:** Audit the shipped "access KMS keys" sample policy and the required cross-account CMK key-policy edits for over-/under-provisioning that AWS owns.

---

## 2. Components, Assets, and Design

**What this page describes:** Aurora's integration with AWS KMS for encryption-at-rest of DB clusters, using **envelope encryption**. There is no Aurora-specific KMS API; the surface is the *configuration + authorization model* around standard RDS and KMS actions.

**Actors / zones:**
- **Customer account/principal** — the IAM user/role that calls `CreateDBCluster` / `RestoreDBClusterFromSnapshot` / `CopyDBClusterSnapshot`. Needs `kms:CreateGrant` + `kms:DescribeKey` on the CMK.
- **RDS/Aurora control plane (service principal `rds.<region>.amazonaws.com`)** — at cluster create, *checks the caller's access to the key* and **creates a KMS grant it uses for the entire lifetime of the cluster**.
- **Amazon EBS (on behalf of Aurora)** — performs the actual volume crypto; appears in the encryption context as `aws:ebs:id`.
- **AWS KMS** — holds the CMK/AMK, key policy, grants, and the CloudTrail record of use. **Service plane — hard stop.**
- **Source vs. consumer account** — in snapshot-share/copy flows, the CMK lives in the *source* account; a consumer cluster restored without its own `KmsKeyId` stays anchored to the source's key.

**Key types (choose at create; immutable after):**
- **AWS owned key (SSE-RDS)** — default for all new clusters created on/after **2026-02-18**; not viewable/manageable.
- **AWS managed key (AMK, `aws/rds`)** — legacy; cannot manage/rotate/delete; cannot be used to share a snapshot.
- **Customer managed key (CMK)** — full customer control; the only key that can be shared cross-account.

**"Resource" identifiers and their shape:**
- `aws:rds:dbc-id` = DB **cluster** resource-ID, e.g. `cluster-CQYSMDPBRZ7BPMH7Y3RTDG5QY` — AWS-generated, opaque, high-entropy, **distinct from the user-chosen `DBClusterIdentifier`**, and **does not exist until the cluster is created**. (RDS-instance twin uses `aws:rds:db-id` — note the name differs.)
- `aws:ebs:id` = EBS volume-ID, e.g. `vol-ad8c6542`.
- Both are written into the **encryption context (AAD)** and into **CloudTrail**.

**Lifecycle states (DoS-relevant):** disabling the CMK → `inaccessible-encryption-credentials-recoverable` (7 days, cluster stopped) → re-enable+restart to recover → else terminal `inaccessible-encryption-credentials` (restore-from-backup only). Recoverable state does **not** apply to clusters that can't stop (e.g. with cross-Region read replicas).

```
 caller (IAM user/role)                         AWS KMS (service plane — HARD STOP)
   | CreateDBCluster(StorageEncrypted,            +--------------------------------+
   |   KmsKeyId=CMK)                               |  CMK / AMK / AWS-owned key      |
   v                                               |  key policy  +  GRANTS          |
 RDS/Aurora control plane  --CreateGrant/Decrypt-->|  CloudTrail (enc. context:      |
   | (creates grant for                            |    aws:rds:dbc-id, aws:ebs:id)  |
   |  lifetime of cluster)                         +--------------------------------+
   v                                                        ^
 EBS (on behalf of Aurora) --Encrypt/Decrypt data key------/
   |
   v
 Aurora/Grover storage volumes (shared fleet — OUT OF SCOPE)

 Cross-account:  source acct CMK  <--- consumer cluster's lifetime grant anchored here
                 (source disable key => consumer cluster DoS)
```

---

## 3. API / Interface Inventory

| Name | Method | New/Existing | Mutating | Internal/External | Functionality | Callable from Internet | Authorized callers | Notes |
|---|---|---|---|---|---|---|---|---|
| `CreateDBCluster` (`StorageEncrypted`, `KmsKeyId`) | RDS API | Existing | Yes | External | Create encrypted cluster; triggers lifetime grant on the CMK | Yes (SigV4) | Caller w/ rds + `kms:CreateGrant`,`kms:DescribeKey` on key | Key immutable after create |
| `RestoreDBClusterFromSnapshot` (`KmsKeyId`) | RDS API | Existing | Yes | External | Restore; **defaults to source key if `KmsKeyId` omitted** | Yes | Caller w/ snapshot + key access | New cluster ⇒ **new** `dbc-id` |
| `CopyDBClusterSnapshot` (`KmsKeyId`, `SourceRegion`, `PreSignedUrl`) | RDS API | Existing | Yes | External | Copy snapshot; same-region keeps source key if omitted, cross-region **requires** `KmsKeyId` | Yes | Caller w/ key access | Re-encryption point |
| `ModifyDBClusterSnapshotAttribute` (`AttributeName=restore`, `ValuesToAdd/Remove`) | RDS API | Existing | Yes | External | Share snapshot to account-ID list (≤20) or `all` (blocked if encrypted) | Yes | Snapshot owner | Bare account-ID allowlist |
| `DescribeDBClusterSnapshotAttributes` | RDS API | Existing | No | External | List who a snapshot is shared with | Yes | Snapshot owner | Grantee roster |
| `ModifyDBCluster` | RDS API | Existing | Yes | External | **Cannot** change the KMS key of a cluster | Yes | Cluster owner | Enforced immutability |
| `start-db-cluster` / `StartDBCluster` | RDS API | Existing | Yes | External | Restart after re-enabling a disabled key | Yes | Cluster owner | Recovery step |
| `DescribeDBClusters` (`StorageEncrypted`) | RDS API | Existing | No | External | Determine if encryption on | Yes | Cluster owner | — |
| `kms:CreateGrant`, `kms:DescribeKey` | KMS API | Existing | Yes/No | **Service plane** | Prereqs the caller needs; RDS creates the grant | Yes | Caller / RDS principal | HARD STOP on AWS-owned material |
| `kms:RevokeGrant` / `kms:RetireGrant` | KMS API | Existing | Yes | Service plane | The *only* reliable per-cluster KMS kill-switch | Yes | Grant admin | Not reachable by RDS IAM deny |

**Undocumented / easily-missed knobs:** there is **no `rds:KmsKeyId` condition key** — `CreateDBCluster`/`RestoreDBClusterFromSnapshot` expose only `rds:StorageEncrypted` (boolean) and `iam:PassedToService`. The *entire* "which key may be used" decision lives in each CMK's key policy, not in any RDS-side IAM guardrail (see Lead 4).

---

## 4. Trust-Boundary Map

| From (actor/zone) | To (resource/zone) | Crossing mechanism | Breach oracle |
|---|---|---|---|
| Consumer account cluster | **Source account's CMK** | Restore/copy without own `KmsKeyId` ⇒ lifetime grant anchored to source key | Source account disables/schedules-delete of its CMK and the consumer's running cluster enters `inaccessible-encryption-credentials` — **a cross-account DoS the consumer cannot prevent or self-heal** is a breach |
| Key administrator (intent: revoke) | Running cluster's KMS access | Key-policy `Deny` / revoke caller's key access | Cluster **keeps decrypting** after the admin believes access was cut — only `RevokeGrant` stops it. The surviving decrypt is the breach of the assumed control |
| Deleted cluster | CMK grant store | `DeleteDBCluster` | A grant remaining on the CMK (`ListGrants`) with no live cluster = orphaned-grant breach; accumulation toward 50k/key = DoS |
| Source account | Consumer cluster identifiers | Encryption context in source's CloudTrail | Source's CloudTrail shows consumer's `aws:rds:dbc-id` + `aws:ebs:id` = cross-account metadata disclosure |
| Customer-authored key policy `Deny *` | RDS service's on-behalf path | KMS policy evaluation incl. account-root enabling statement | A least-privilege `Deny` that excepts only the human IAM user **breaks the whole account's RDS integration** (fail-closed trap) and pushes the operator to loosen scope (fail-open outcome) |
| Any customer surface | **AWS KMS / EBS-on-behalf / Grover storage** | envelope-encryption crypto ops | **Hard stop.** Any AWS-owned identity/key/grant principal = disclosure, not a finding |

---

## 5. Recommended Areas of Focus (one block per firing lens, priority order)

### Area 1 — Grant outlives the revocation the admin reaches for (Lens AA + S + U) — **PRIORITY**
**Background:** At create, "Aurora checks if the calling principal has access to the KMS key and generates a grant from the KMS key that it uses for the **entire lifetime of the DB cluster**. Revoking the calling principal's access to the KMS key does not affect a running database." KMS evaluates grants as an **independent, additive** authorization path: a principal uses granted permissions "without specifying the grant, just as they would if the permissions came from a key policy"; access is cut only by an explicit `Deny` **against the grant's own grantee** or by `RevokeGrant`/`RetireGrant`.
**Security Concern:** The grant's grantee is the **RDS service principal**, not the human caller. A key-policy `Deny` aimed at the human (or revoking the human's key access) is therefore **inert** against the running cluster. An administrator's intuitive "I denied that user, so I cut off the database" is false; the documented-but-easy-to-miss truth is that only `RevokeGrant` is a kill-switch.
**High-level Test Scenarios (falsifiable claims):**
- *Claim:* After create, adding `Deny kms:Decrypt` to the CMK key policy targeting the creating principal does not stop the cluster from serving reads. → *Oracle:* cluster stays `available`, queries succeed; CloudTrail shows KMS `Decrypt` authorized via grant. → Severity: **Medium (governance trap; High where this is the sole believed revocation control).**
- *Claim:* Revoking the creating principal's IAM/key access leaves the cluster fully functional (as the doc states) — confirming the independent-grant model. → *Oracle:* no state change.
- *Claim:* Only `RevokeGrant`/`RetireGrant` against the RDS grant stops the cluster (drives it to `inaccessible-encryption-credentials-recoverable`). → *Oracle:* state transition after RevokeGrant only.
**Doc evidence:** `Overview.Encryption.html` (grant-lifetime sentence); KMS `policy-evaluation.html`, `grants.html`, `key-policies.html`. **Severity-if-true:** Medium–High (documented-guarantee-vs-enforcement; the control a reviewer trusts is the wrong one).

### Area 2 — Cross-account CMK = source account's kill-switch over a consumer cluster (Lens A + AA + H) — **PRIORITY**
**Background:** "If you create a DB cluster from the snapshot without specifying a different KMS key, the new cluster uses the KMS key from the source account... **disabling the key impacts all DB clusters encrypted with that key**. To prevent this, specify a different key during the snapshot copy operation." Combined with: disabling the CMK sends the cluster to `inaccessible-encryption-credentials-recoverable` (7 days) → terminal `inaccessible-encryption-credentials`. And: "Once you have created an encrypted DB cluster, you can't change the KMS key used by that DB cluster."
**Security Concern:** A consumer who restores from a shared snapshot **without** passing their own key is permanently anchored to a CMK administered entirely by the **source** account. The source can, unilaterally and without documented notice to the consumer, **disable or schedule deletion** of that key and destroy the consumer's running cluster within 7 days. The consumer **cannot re-key a running cluster** to escape the dependency (only via snapshot→restore with a new key, i.e. downtime). This is a cross-account availability dependency, not a mere footgun.
**High-level Test Scenarios:**
- *Claim:* Consumer cluster restored from source's shared snapshot (no own `KmsKeyId`) is anchored to the source CMK. → *Oracle:* consumer `DescribeDBClusters` shows `KmsKeyId` = source-account key ARN.
- *Claim:* Source disabling that CMK drives the consumer cluster to `inaccessible-encryption-credentials-recoverable` with the source taking no action in the consumer account. → *Oracle:* consumer cluster state transition attributable solely to a source-side `DisableKey`. → Severity: **High (cross-tenant DoS).**
- *Refute path:* if the consumer passed its own key at copy/restore, the source disable must have **no** effect (confirms the documented mitigation). Test both arms.
- *Adjacent (confidentiality):* the docs **do not** explicitly assert "the key-owning account cannot read the resource-owning account's plaintext." Treat "source cannot decrypt consumer data" as an **inferred** control (grant model + storage in consumer account), not a documented guarantee — flag as a doc-gap to verify against KMS grant semantics, but **do not attempt to read consumer data through the source key (service-plane hard stop).**
**Doc evidence:** `Overview.Encryption.html`; `USER_CopyDBClusterSnapshot.CrossAccount.html`; `share-encrypted-snapshot.html`. **Severity-if-true:** High (cross-account availability dependency / DoS).

### Area 3 — Orphaned per-cluster grant on delete → grant-quota DoS (Lens AA + L)
**Background:** The Aurora page documents grant *creation* but is **silent on deletion**. The generic KMS `grants.html` says managed services "create a grant on behalf of a user... and **retire the grant as soon as its task is complete**" — which *contradicts* "entire lifetime of the DB cluster" and says nothing about the `DeleteDBCluster` case. Each CMK has a hard limit of **50,000 grants** (not applicable to AWS-managed keys).
**Security Concern:** If RDS fails to `RetireGrant`/`RevokeGrant` on cluster teardown (forced deletes, snapshot-retained deletes, failed deletes), grants accumulate on a shared CMK with no live resource — a stale-grant blast-radius inflation and a plausible **grant-exhaustion DoS**: once a heavily-reused CMK hits 50k grants, new `CreateDBCluster`/restore calls that need a grant fail account-wide.
**High-level Test Scenarios:**
- *Claim:* Creating and then deleting an encrypted cluster leaves a grant on the CMK (`kms:ListGrants`). → *Oracle:* grant count does not return to baseline after `DeleteDBCluster`; CloudTrail shows no `RetireGrant`/`RevokeGrant` around the delete.
- *Claim:* Churn of create/delete against one CMK monotonically grows grant count toward 50k. → *Oracle:* count grows per cycle. → Severity: **Medium (self-inflicted) / High if one tenant can drive a shared/cross-account CMK to the limit and deny others.**
**Doc evidence:** `Overview.Encryption.Keys.html`; KMS `grants.html`, `resource-limits.html`. **Severity-if-true:** Medium–High. **Stop condition:** this is a hypothesis; a single clean teardown that *does* retire the grant refutes it.

### Area 4 — No `rds:` condition key to constrain which CMK is used (Lens S + U)
**Background:** The RDS Service Authorization Reference exposes only tag/attribute condition keys (`rds:cluster-tag/*`, `rds:StorageEncrypted` boolean, `rds:DatabaseClass`, …) and `iam:PassedToService`. There is **no `rds:KmsKeyId`-style key** analogous to S3's `s3:x-amz-server-side-encryption-aws-kms-key-id`.
**Security Concern:** An org cannot centrally enforce "only key X may encrypt prod clusters" via an RDS IAM/SCP condition — the only lever is each CMK's own key policy, applied key-by-key. A principal with `kms:CreateGrant`+`kms:DescribeKey` on *any* key and rds create rights can choose an arbitrary (incl. weaker-policy or wrong-blast-radius) CMK, and no RDS-side guardrail refuses it. SCP authors who assume RDS has resource-level KMS scoping build an **inert** control.
**High-level Test Scenarios:**
- *Claim:* An SCP/IAM `Condition` attempting to pin `rds:KmsKeyId` (or similar) on `CreateDBCluster` has no effect because the key does not exist. → *Oracle:* the condition never matches / policy validation ignores it; a cluster is created with a non-approved key. → Severity: **Medium (unscopable governance gap).**
**Doc evidence:** `list_amazonrds.html`; Aurora Keys page (CMK auth section). **Severity-if-true:** Medium (owner-to-fix mixed: AWS owns the missing key; customer owns composition).

### Area 5 — Encryption-context & ViaService guardrails are brittle / one-shot (Lens S + H + U)
**Background:** The page points customers at `kms:ViaService = rds.<region>.amazonaws.com` and at using the RDS encryption context (`kms:EncryptionContext:aws:rds:dbc-id`) as key-policy conditions. But: `kms:ViaService` "only applies for Forward access sessions" — it gates the **grant-creation moment**, not the lifetime `Decrypt`/`Encrypt` the grant authorizes. And `aws:rds:dbc-id` is an **opaque, post-creation, per-cluster** value.
**Security Concern:**
- *ViaService inertness:* operators believe `kms:ViaService` durably confines the key to RDS use; in fact once the grant exists the key's ongoing use is authorized by the grant's grantee independent of ViaService. The real long-term constraint is the grant's `Operations`/`SourceArn`, not ViaService.
- *Encryption-context brittleness:* you cannot write a key-policy condition pinning a CMK to "cluster X" **before** X exists (no `dbc-id` yet), and every **restore/clone creates a new `dbc-id`**, silently breaking a previously-correct condition. No doc flags this restore-breaks-the-condition interaction.
- *Name-mismatch (Lens S fail-inert):* Aurora cluster context key is `aws:rds:dbc-id`; the RDS-instance twin is `aws:rds:db-id`. A `Deny`/`Allow` scoped to one name is **inert** against operations that populate the other — a copy-paste from RDS-instance guidance onto an Aurora cluster key silently does nothing.
**High-level Test Scenarios:**
- *Claim:* A CMK key policy restricting `kms:ViaService` to RDS still permits the cluster to decrypt after the grant exists even for request paths ViaService would not cover. → *Oracle:* decrypt authorized via grant, not via a ViaService-forwarded session.
- *Claim:* A key-policy condition `kms:EncryptionContext:aws:rds:dbc-id = <old cluster id>` stops matching after a restore (new cluster id), silently removing the intended scoping. → *Oracle:* restored cluster uses the key despite the stale condition, or is unexpectedly denied — either proves brittleness.
- *Claim:* A `Deny` keyed on `aws:rds:db-id` has no effect on an Aurora **cluster** operation (which uses `aws:rds:dbc-id`). → *Oracle:* operation proceeds despite the Deny.
**Doc evidence:** Aurora Keys page (Tip + encryption-context section); KMS `policy-conditions.html` (ViaService/FAS note). **Severity-if-true:** Medium (guardrails weaker/more brittle than the docs imply).

### Area 6 — Cross-account CloudTrail metadata leak via encryption context (Lens O + A)
**Background:** "The encryption context is also written to your AWS CloudTrail logs." In a shared-key flow the key is the **source** account's, so the source's own CloudTrail records every use driven by the consumer's standing grant, carrying `aws:rds:dbc-id` and `aws:ebs:id`.
**Security Concern:** The source account passively learns the consumer's cluster resource-ID and EBS volume-IDs (resource enumeration / activity-timing side channel) independent of data confidentiality.
**High-level Test Scenarios:**
- *Claim:* Source-account CloudTrail/KMS events contain the consumer cluster's `aws:rds:dbc-id` and `aws:ebs:id` whenever the consumer cluster does crypto ops. → *Oracle:* source CloudTrail `kms.amazonaws.com` events with the consumer's context. → Severity: **Low–Informational (cross-account metadata/timing leak).**
**Doc evidence:** Aurora Keys page (encryption-context/CloudTrail). Note: cross-account "key-owner also logs the usage" is corroborated by the KMS CloudTrail docs, not by an Aurora sentence — verify directly. **Severity-if-true:** Low–Informational.

### Area 7 — AWS-authored IAM artifact + cross-account key-policy edits audit (Lens R + S)
**Background:** The service ships `AuroraMySQL.Integrating.Authorizing.IAM.KMSCreatePolicy` (a sample IAM policy granting `kms:Decrypt` on one key ARN) and, for cross-account sharing, instructs the source to edit the **CMK key policy** to add the target account as `Principal` and allow `kms:CreateGrant`.
**Security Concern:** These are AWS-authored/uneditable-pattern artifacts the customer copies verbatim — a weak default here is AWS's defect, not a customer footgun.
**High-level Test Scenarios:**
- *Claim (under-provision):* the sample grants only `kms:Decrypt` while the Keys page says create needs `kms:CreateGrant`+`kms:DescribeKey` — a copier following the sample for a create path fails closed and is pushed to broaden. → *Oracle:* create fails with only the sample policy. → Severity: **Low (doc inconsistency / induced broadening).**
- *Claim (over-provision/land for broad grants):* the cross-account key-policy edit, if authored by copy-paste from unrelated clone/zero-ETL examples, adds `kms:Decrypt`+`kms:GenerateDataKey*`+`kms:CreateGrant` for the whole target account root — broader than the documented `CreateGrant`+`DescribeKey` minimum, letting target-account principals use the key beyond snapshot copy. → *Oracle:* a target-account IAM user (not the RDS path) can call `kms:Decrypt` on the source key directly. → Severity: **Medium (cross-workload key reach).**
- *Doc-integrity (Lens U):* the shipped policy's console steps say to enter the KMS key identifier in a field labeled **"Log Stream Name"** (stale copy-paste from CloudWatch Logs docs) — an AWS-owned doc defect worth filing.
**Doc evidence:** `AuroraMySQL.Integrating.Authorizing.IAM.KMSCreatePolicy.html`; `USER_CopyDBClusterSnapshot.CrossAccount.html`. **Severity-if-true:** Low–Medium (AWS-authored; Tier-2 reportable).

### Area 8 — Snapshot-share grantee validation & AMK-share re-homing (Lens AA + P)
**Background:** Sharing is `ModifyDBClusterSnapshotAttribute(restore, ValuesToAdd=[accountId…])` — a **bare numeric account-ID allowlist**, up to 20, with `all` blocked for encrypted. AMK-encrypted snapshots **cannot** be shared; the documented workaround forces copying onto a customer CMK and authoring a cross-account key policy.
**Security Concern:** No documented validation that a target account ID is real/active/owned-by-expected-org → classic account-ID-typo / confused-recipient exposure (the RDS analogue of public-snapshot misconfig). The AMK→CMK workaround is the exact point where over-broad key policies get introduced (chains to Area 7).
**High-level Test Scenarios:**
- *Claim:* `ModifyDBClusterSnapshotAttribute` accepts a nonexistent / unrelated account ID with no existence/membership check (snapshot becomes restorable by that account if it ever exists / is attacker-registered). → *Oracle:* share succeeds for an account ID the owner does not control; later that account can `DescribeDBClusterSnapshots --include-shared`. → Severity: **Medium (grantee not validated).**
- *Confirmed null:* encrypted snapshots cannot be shared `all` (public) — structurally blocked at console and API. Record as a closed boundary.
- *Adjacent (Lens EE flavor):* if an attacker pre-registers / controls the typo'd target account, this becomes a cross-account exfil land-grab — rate at the exfil severity if the chain holds.
**Doc evidence:** `aurora-share-snapshot.html`; `share-encrypted-snapshot.html`. **Severity-if-true:** Medium (grantee-validation gap); null for encrypted-public.

### Area 9 — Default-encryption (2026-02-18) inheritance matrix → compliance false-belief (Lens U) — **NEW surface**
**Background:** "All new database clusters created on or after **February 18, 2026** ... are encrypted at rest" with an AWS-owned key by default — **but** "Clones, snapshot copies, and Amazon Aurora replicas (read instances) created from an **unencrypted source** are **not** automatically encrypted. They inherit the encryption state of their source." And "restore operations outside the Amazon Aurora cluster will produce encrypted instances."
**Security Concern:** The headline ("new clusters encrypted by default") invites the belief that *everything* is now encrypted, while clones/copies/replicas of pre-cutoff unencrypted clusters remain plaintext. An auditor or SCP built on "created after 2026-02-18 ⇒ encrypted" is wrong for the inherited-state children. This is a documented-guarantee-vs-reality gap a compliance control could be built on falsely.
**High-level Test Scenarios:**
- *Claim:* A replica/clone/snapshot-copy of an unencrypted pre-cutoff cluster created *after* 2026-02-18 is still unencrypted (`StorageEncrypted=false`). → *Oracle:* `DescribeDBClusters`/snapshot shows `false` despite post-cutoff creation. → Severity: **Low–Informational (false compliance signal), but file as AWS-owned doc/behavior clarity gap.**
- *Doc-integrity:* "AWS managed key" (Overview page) vs "default KMS key" (share-encrypted-snapshot page) wording for the un-shareable-snapshot rule — reconcile; minor AWS-owned inconsistency.
**Doc evidence:** `Overview.Encryption.html` (overview + important note). **Severity-if-true:** Low–Informational.

---

## 6. Threat Model Test Objectives

| Threat / Test Case | Component | Documented mitigation to attack |
|---|---|---|
| Admin "revokes" via key-policy Deny but cluster keeps decrypting | KMS grant vs key policy | "Revoking the calling principal's access... does not affect a running database" (so what actually stops it?) |
| Source account disables CMK → consumer cluster destroyed | Cross-account shared key | "disabling the key impacts all DB clusters encrypted with that key... specify a different key during the snapshot copy" |
| Stale grant persists after DeleteDBCluster; 50k/key exhaustion | Grant lifecycle | (undocumented — grant cleanup on delete not stated) |
| SCP tries to pin allowed CMK via `rds:` condition | RDS IAM condition keys | none — only `rds:StorageEncrypted` boolean exists |
| `kms:ViaService` assumed to confine key for cluster lifetime | KMS FAS condition | ViaService "only applies for Forward access sessions" (grant-creation only) |
| Encryption-context key-policy condition breaks after restore | `aws:rds:dbc-id` opaqueness | encryption context "can help you identify the DB cluster" (not presented as a scoping guarantee) |
| `Deny *` key policy breaks whole-account RDS integration | KMS key-policy evaluation | "you must specify a condition to allow the resource owning account" |
| Snapshot shared to wrong/attacker account ID | `ModifyDBClusterSnapshotAttribute` | account-ID allowlist (≤20); `all` blocked for encrypted |
| Post-cutoff clone of unencrypted source still plaintext | Default-encryption inheritance | "inherit the encryption state of their source" |
| Source CloudTrail leaks consumer cluster/volume IDs | Encryption context in logs | context "written to your CloudTrail logs" |

---

## 7. Out-of-Scope Risk Categories (state confidently)

- **AWS KMS / EBS / Grover service plane** — key material, the RDS grant's internal operating principal, envelope-encryption crypto correctness, AWS-owned-key internals. **Hard stop; disclose, don't exploit.**
- **Shared Aurora/Grover storage fleet** and IMDS on managed hosts — AWS-managed, shared-responsibility line.
- **Customer-authored** least-privilege mistakes in *their own* IAM policies/key policies — footguns, not findings (the exception: the AWS-*authored* sample policy and the AWS-documented cross-account key-policy edit in Area 7, which are in scope as Tier-2).
- **Single-tenant self-DoS** (disabling your own key, exhausting your own CMK's grants) — out of scope; only cross-account/shared-key variants are in scope.
- **The documented, intended inconvenience** that you can't change a cluster's key or turn off encryption — product behavior, not a bug.
- **Confidentiality of consumer data from the source key owner** — treated as an inferred control to verify against KMS docs, **not** to be tested by attempting cross-account decryption (hard stop).

---

## 8. Null Hypotheses / Doc Gaps (pages checked)

- **Lens K (prompt injection) / F (translation-layer) / G (SSRF) / Q (upload) / BB / CC / DD / FF / W** — **N/A.** Checked `Overview.Encryption.Keys.md`, `Overview.Encryption.md`, `share-encrypted-snapshot.md`, `AuroraMySQL.Integrating.Authorizing.IAM.KMSCreatePolicy.md`, cross-account/cross-region copy pages: this surface is pure KMS-configuration/authorization. No LLM/agent, no server-side fetch field, no upload field, no multi-parser request path, no token/JWT, no attestation condition keys, no caching layer.
- **Lens D / V (network segmentation)** — **N/A for this page.** Encryption-at-rest config exposes no ENI/control-plane reachability. (Network boundaries belong to other Aurora pages.)
- **Lens Y (transport/TLS/sig)** — mostly covered elsewhere; this page's "Encryption in transit" subsection (on the parent Overview page) asserts physical-layer + Nitro AEAD encryption between instances — a Lens-U guarantee, but no condition key to *enforce* a TLS floor is in scope here; note as a cross-reference, not a lead.
- **Public sharing of encrypted snapshots** — **confirmed closed** (structurally blocked). A genuine null.
- **Open doc gaps to resolve before/while hunting:**
  1. Grant retirement on `DeleteDBCluster` — undocumented (Area 3).
  2. Exact `Operations` set of the RDS-created grant — not stated for RDS by name; inferred from generic KMS examples (`Encrypt`/`Decrypt`/`GenerateDataKey`/`DescribeKey`).
  3. Whether the source key owner can decrypt consumer data — not asserted either way (Area 2 adjacent; verify via KMS, do not test).
  4. Cross-account CloudTrail-for-key-owner claim — corroborated by KMS docs, not the Aurora page (Area 6).

---

### Kill-chain note
The highest-impact composed path here is **Area 2 → Area 3 → Area 1**: a cross-account consumer anchored to the source's CMK (Area 2) whose grants may never retire (Area 3), where the consumer's intuitive revocation controls are all inert (Area 1) — meaning a source account holds a durable, hard-to-detect kill-switch and the consumer has no reliable self-service way to sever the dependency short of a snapshot-restore with downtime. Rate the composed lead at the end-of-chain severity (**High**, cross-account availability).
