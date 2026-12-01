---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AcceptCurationProposal.html
---

# AcceptCurationProposal

Accepts a curation proposal and applies its change to the agent context.

## Request Parameters
<a name="API_AcceptCurationProposal_RequestParameters"></a>

 ** agentContextId **
The agent context that the proposal belongs to, by its ID or ARN. If the proposal belongs to another agent context, the request fails with `ResourceNotFoundException`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:agent-context/)?[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** clientToken **
A unique, case-sensitive identifier that you provide to make the request idempotent. For 8 hours, a retry with the same token returns the proposal's current state, and the same token used with another proposal returns a `ValidationException`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: No

 ** curationProposalId **
The ID of the proposal to accept.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** revisionId **
The revisionId the curator observed. A mismatch means a stale view.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`
Required: Yes

## Response Elements
<a name="API_AcceptCurationProposal_ResponseElements"></a>

The following elements are returned by the service.

 ** accessControl **
Who can read the authorizing change set's content. See `AccessControl`. If the value is `ACL_RESTRICTED`, `ListChangeSetOperations` on `changeSetId` returns the operations only to an allowed end user. Any other caller gets `AccessDeniedException`, and `GetChangeSet` returns only metadata, and the proposal's title has no node names or edge endpoints. The service returns `accessControl` on every proposal.
Valid values:
+  `ACL_RESTRICTED` - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's `title` names no nodes or edges.
+  `NO_ACL` - Every caller can read the content.
Type: String
Valid Values: `ACL_RESTRICTED | NO_ACL`

 ** agentContextId **
The agent context's ID.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:agent-context/)?[a-z0-9]+(-[a-z0-9]+)*`

 ** changeSetId **
The change set this proposal reviews. UpdateChangeSet edits that change set in place, so this ID never changes.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`

 ** createdAt **
The date and time when the curation proposal was created.
Type: Timestamp

 ** expiresAt **
The date and time when the review window closes, which is when a holding policy's `autoRejectAfterSeconds` elapses. If no curator has decided the proposal by then, AWS Context rejects it with `statusReasonCode` `REQUEST_EXPIRED`. Present only while `status` is `PENDING_REVIEW` and a holding policy set a window. Absent on every other status.
Type: Timestamp

 ** generatedBy **
The activity that generated the change set (see `Activity`). This member can be absent, so handle a proposal that has no activity. For example, it's absent when the change set is unreadable, when AWS Context wrote the change set to load an ontology's schema, when the change set records a connection's removal, and when this API version doesn't recognize the activity.
Type: String
Valid Values: `DATA_SOURCE_EXTRACTION | DATA_SOURCE_INGESTION | ENTITY_RESOLUTION | ONTOLOGY_GROUNDING | TRACE_ANALYSIS | IMPORT_DATA_DICTIONARY_TASK | IMPORT_VERIFIED_QUERIES_TASK | IMPORT_ONTOLOGY_TASK | DIRECT_MODIFICATION`

 ** id **
The proposal's opaque instance ID. Requests take it as `curationProposalId`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`

 ** revisionId **
An opaque revision token. Pass it back as `revisionId` when you accept or reject the proposal.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\x21-\x7E]+`

 ** status **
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

 ** statusReason **
Why AWS Context closed the proposal. Set on an `ARCHIVED` proposal. Absent otherwise.
Type: [StatusReason](API_StatusReason.md) object

 ** statusReasonCode **
Why the service decided the proposal, when it did: REQUEST\_EXPIRED when a holding policy's auto-reject window passed with no decision. Absent when a curator decided it.
Valid values:
+  `REQUEST_EXPIRED` - The auto-reject window of a policy that held the proposal passed with no decision, so the service rejected it.
+  `CONNECTION_REMOVED` - The connection was removed from the agent context. AWS Context removes the data that only that connection produced, and archives the connection's pending proposals.
Type: String
Valid Values: `REQUEST_EXPIRED | CONNECTION_REMOVED`

 ** title **
A one-line English title that AWS Context composes for the proposal, at most 1,024 characters. For example, `Add 'orders' and 2 more entities, and 20 relationships`, `Add 'orders → customers' and 2 more relationships`, or `Associate ontology 'my-ontology' version 2`. The title names the lead node (the node that starts the most edges, otherwise the first node) by its name, or by its ID if it has no name. For an edge-only change, it names the lead relationship's two node IDs. For an ontology load, it names the ontology ID and version. The title is for display only. It is not translated and is not meant to be parsed.
For an `ACL_RESTRICTED` change set (see `accessControl`), the title contains only the verb and the counts, with no node, edge, type, or ontology. The title is absent when the change set is unreadable or has nothing to describe, such as a change set that records a connection's removal. A node name or ID, ontology ID, or ontology version longer than 128 characters is truncated to 128 characters, ending in `…`.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.

 ** triggeringPolicies **
The policies that routed this change set to review (the `HOLD_FOR_REVIEW` entries in the change set's evaluation). Absent if none held it.
Type: Array of [TriggeringPolicy](API_TriggeringPolicy.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** updatedAt **
The date and time when the curation proposal was last updated, such as when its change set was edited or the proposal was decided. Equal to `createdAt` until the first update.
Type: Timestamp

## Errors
<a name="API_AcceptCurationProposal_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.
 ** message **
A message that describes the error.
 ** resourceId **
The ID of the resource that caused the conflict. When several resources caused it, a comma-separated list of their IDs.
 ** resourceType **
The type of the resource that caused the conflict.
Valid values:
+  `agent-context` - An agent context.
+  `connection` - A connection.
+  `curation-policy` - A curation policy.
+  `evaluation` - Reserved for future use.
+  `ontology` - An ontology.
+  `ontology-induction` - An ontology induction.
+  `resource-policy` - A resource-based policy.
HTTP Status Code: 409

 ** InternalServerException **
The request failed because of an internal error. Retry the request.
 ** message **
A message that describes the error.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.
 ** message **
A message that describes the error.
 ** resourceId **
The ID of the resource that was not found.
 ** resourceType **
The type of the resource that wasn't found.
Valid values:
+  `agent-context` - An agent context.
+  `connection` - A connection.
+  `curation-policy` - A curation policy.
+  `evaluation` - Reserved for future use.
+  `ontology` - An ontology.
+  `ontology-induction` - An ontology induction.
+  `resource-policy` - A resource-based policy.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because it exceeded a request rate quota. Wait, then retry the request.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the quota that throttled the request.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request, if AWS Context provides one.
 ** serviceCode **
The code of the service whose quota throttled the request.
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.
 ** fieldList **
The fields that failed validation, each with a message that describes why.
 ** message **
A message that describes the error.
 ** reason **
The reason that the input failed validation. Valid values:
+  `unknownOperation` - The operation isn't recognized.
+  `cannotParse` - The request couldn't be parsed.
+  `fieldValidationFailed` - One or more fields failed validation. `fieldList` describes them.
+  `other` - Another reason. `message` describes it.
HTTP Status Code: 400

## See Also
<a name="API_AcceptCurationProposal_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/context-2022-07-26/AcceptCurationProposal)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/context-2022-07-26/AcceptCurationProposal)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AcceptCurationProposal)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/context-2022-07-26/AcceptCurationProposal)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AcceptCurationProposal)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/context-2022-07-26/AcceptCurationProposal)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/context-2022-07-26/AcceptCurationProposal)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/context-2022-07-26/AcceptCurationProposal)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/context-2022-07-26/AcceptCurationProposal)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AcceptCurationProposal)
