---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_CurationProposalSummary.html
---

# CurationProposalSummary

A summary of a curation proposal, as returned by ListCurationProposals.

## Contents
<a name="API_CurationProposalSummary_Contents"></a>

 ** agentContextId **   <a name="context-Type-CurationProposalSummary-agentContextId"></a>
The agent context's ID.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:agent-context/)?[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** changeSetId **   <a name="context-Type-CurationProposalSummary-changeSetId"></a>
The change set this proposal reviews. UpdateChangeSet edits that change set in place, so this ID never changes.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** createdAt **   <a name="context-Type-CurationProposalSummary-createdAt"></a>
The date and time when the curation proposal was created.
Type: Timestamp
Required: Yes

 ** id **   <a name="context-Type-CurationProposalSummary-id"></a>
The proposal's opaque instance ID. Requests take it as `curationProposalId`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** revisionId **   <a name="context-Type-CurationProposalSummary-revisionId"></a>
An opaque revision token. Pass it back as `revisionId` when you accept or reject the proposal.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: Yes

 ** status **   <a name="context-Type-CurationProposalSummary-status"></a>
The status of the curation proposal, such as `PENDING_REVIEW` while it waits for a decision, `APPROVED` or `REJECTED` once it is decided, or `ARCHIVED` when the connection that produced it was removed from the agent context. New values can be added, so handle a status that you don't recognize.
Valid values:
+  `PENDING_REVIEW` - Waiting for a curator's decision. The only status Accept and Reject act on.
+  `APPROVED` - A curator accepted it. Its change set is published or publishing.
+  `REJECTED` - Closed without applying its change set: a curator rejected it, or the service did when a holding policy's review window passed with no decision (`statusReasonCode` REQUEST\_EXPIRED).
+  `SUPERSEDED` - A newer proposal for the same document replaced it.
+  `FAILED` - The proposal was accepted, but publishing its change set failed. This status is final. To apply the change, submit it again.
+  `PUBLISHING` - Accepted and publishing asynchronously (an ontology-schema publish). The status then changes to APPROVED or FAILED.
+  `ARCHIVED` - The connection that produced it was removed from the agent context. `statusReason.code` is CONNECTION\_REMOVED.
Type: String
Valid Values: `PENDING_REVIEW | APPROVED | REJECTED | SUPERSEDED | FAILED | PUBLISHING | ARCHIVED`
Required: Yes

 ** updatedAt **   <a name="context-Type-CurationProposalSummary-updatedAt"></a>
The date and time when the curation proposal was last updated, such as when its change set was edited or the proposal was decided. Equal to `createdAt` until the first update.
Type: Timestamp
Required: Yes

 ** accessControl **   <a name="context-Type-CurationProposalSummary-accessControl"></a>
Who can read the authorizing change set's content. See `AccessControl`. If the value is `ACL_RESTRICTED`, `ListChangeSetOperations` on `changeSetId` returns the operations only to an allowed end user. Any other caller gets `AccessDeniedException`, and `GetChangeSet` returns only metadata, and the proposal's title has no node names or edge endpoints. The service returns `accessControl` on every proposal.
Valid values:
+  `ACL_RESTRICTED` - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's `title` names no nodes or edges.
+  `NO_ACL` - Every caller can read the content.
Type: String
Valid Values: `ACL_RESTRICTED | NO_ACL`
Required: No

 ** expiresAt **   <a name="context-Type-CurationProposalSummary-expiresAt"></a>
The date and time when the review window closes, which is when a holding policy's `autoRejectAfterSeconds` elapses. If no curator has decided the proposal by then, AWS Context rejects it with `statusReasonCode` `REQUEST_EXPIRED`. Present only while `status` is `PENDING_REVIEW` and a holding policy set a window. Absent on every other status.
Type: Timestamp
Required: No

 ** generatedBy **   <a name="context-Type-CurationProposalSummary-generatedBy"></a>
The activity that generated the change set (see `Activity`). This member can be absent, so handle a proposal that has no activity. For example, it's absent when the change set is unreadable, when AWS Context wrote the change set to load an ontology's schema, when the change set records a connection's removal, and when this API version doesn't recognize the activity.
Type: String
Valid Values: `DATA_SOURCE_EXTRACTION | DATA_SOURCE_INGESTION | ENTITY_RESOLUTION | ONTOLOGY_GROUNDING | TRACE_ANALYSIS | IMPORT_DATA_DICTIONARY_TASK | IMPORT_VERIFIED_QUERIES_TASK | IMPORT_ONTOLOGY_TASK | DIRECT_MODIFICATION`
Required: No

 ** statusReason **   <a name="context-Type-CurationProposalSummary-statusReason"></a>
Why AWS Context closed the proposal. Set on an `ARCHIVED` proposal. Absent otherwise.
Type: [StatusReason](API_StatusReason.md) object
Required: No

 ** statusReasonCode **   <a name="context-Type-CurationProposalSummary-statusReasonCode"></a>
Why the service decided the proposal, when it did: REQUEST\_EXPIRED when a holding policy's auto-reject window passed with no decision. Absent when a curator decided it.
Valid values:
+  `REQUEST_EXPIRED` - The auto-reject window of a policy that held the proposal passed with no decision, so the service rejected it.
+  `CONNECTION_REMOVED` - The connection was removed from the agent context. AWS Context removes the data that only that connection produced, and archives the connection's pending proposals.
Type: String
Valid Values: `REQUEST_EXPIRED | CONNECTION_REMOVED`
Required: No

 ** title **   <a name="context-Type-CurationProposalSummary-title"></a>
A one-line English title that AWS Context composes for the proposal, at most 1,024 characters. For example, `Add 'orders' and 2 more entities, and 20 relationships`, `Add 'orders → customers' and 2 more relationships`, or `Associate ontology 'my-ontology' version 2`. The title names the lead node (the node that starts the most edges, otherwise the first node) by its name, or by its ID if it has no name. For an edge-only change, it names the lead relationship's two node IDs. For an ontology load, it names the ontology ID and version. The title is for display only. It is not translated and is not meant to be parsed.
For an `ACL_RESTRICTED` change set (see `accessControl`), the title contains only the verb and the counts, with no node, edge, type, or ontology. The title is absent when the change set is unreadable or has nothing to describe, such as a change set that records a connection's removal. A node name or ID, ontology ID, or ontology version longer than 128 characters is truncated to 128 characters, ending in `…`.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

## See Also
<a name="API_CurationProposalSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/CurationProposalSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/CurationProposalSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/CurationProposalSummary)
