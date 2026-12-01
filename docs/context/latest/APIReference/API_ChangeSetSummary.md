---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_ChangeSetSummary.html
---

# ChangeSetSummary

A summary of a change set's latest version, as returned by ListChangeSets.

## Contents
<a name="API_ChangeSetSummary_Contents"></a>

 ** agentContextId **   <a name="context-Type-ChangeSetSummary-agentContextId"></a>
The agent context's ID.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:agent-context/)?[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** createdAt **   <a name="context-Type-ChangeSetSummary-createdAt"></a>
The date and time when the change set was created.
Type: Timestamp
Required: Yes

 ** id **   <a name="context-Type-ChangeSetSummary-id"></a>
The change set's opaque instance ID. Requests take it as `changeSetId`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** status **   <a name="context-Type-ChangeSetSummary-status"></a>
The status of the change set. Valid values:
+  `DRAFT` - AWS Context is evaluating the change set against the agent context's curation policies.
+  `PENDING` - Held for review as a curation proposal. While the change set is `PENDING`, you can remove operations from it with `UpdateChangeSet`.
+  `AUTHORIZED` - The change set is approved, and AWS Context is applying it.
+  `SUPPRESSED` - AWS Context won't apply the change set, because a curation policy denied it or its curation proposal was closed without approval.
+  `PUBLISHED` - AWS Context applied the change set to the agent context.
+  `FAILED` - AWS Context couldn't apply the change set.
 `SUPPRESSED` and `PUBLISHED` are final. A `FAILED` change set can still change to `PUBLISHED` or `PENDING` if AWS Context retries applying it. New values can be added, so handle a status that you don't recognize.
Type: String
Valid Values: `DRAFT | PENDING | AUTHORIZED | SUPPRESSED | PUBLISHED | FAILED`
Required: Yes

 ** updatedAt **   <a name="context-Type-ChangeSetSummary-updatedAt"></a>
The date and time when the change set was last updated, such as when its status changed or its operations were edited.
Type: Timestamp
Required: Yes

 ** accessControl **   <a name="context-Type-ChangeSetSummary-accessControl"></a>
See `AccessControl`. The service returns it on every item.
Valid values:
+  `ACL_RESTRICTED` - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's `title` names no nodes or edges.
+  `NO_ACL` - Every caller can read the content.
Type: String
Valid Values: `ACL_RESTRICTED | NO_ACL`
Required: No

 ** generatedBy **   <a name="context-Type-ChangeSetSummary-generatedBy"></a>
The activity that generated the change set. A change set that an `IMPORT_ONTOLOGY` task writes carries `IMPORT_ONTOLOGY_TASK`, and one that a `CreateChangeSet` call makes carries `DIRECT_MODIFICATION`. A sync of a connected data source's own metadata, such as an AWS Glue Data Catalog sync, carries `DATA_SOURCE_INGESTION`. To list the change sets that carry a value, filter `ListChangeSets` on it.
This member can be absent, so handle a change set that has no activity. For example, it's absent on a change set that records a connection's removal, on a change set that AWS Context wrote when it loaded an ontology's schema, and on a change set whose activity this API version doesn't recognize.
Type: String
Valid Values: `DATA_SOURCE_EXTRACTION | DATA_SOURCE_INGESTION | ENTITY_RESOLUTION | ONTOLOGY_GROUNDING | TRACE_ANALYSIS | IMPORT_DATA_DICTIONARY_TASK | IMPORT_VERIFIED_QUERIES_TASK | IMPORT_ONTOLOGY_TASK | DIRECT_MODIFICATION`
Required: No

 ** statusReason **   <a name="context-Type-ChangeSetSummary-statusReason"></a>
Why AWS Context created or closed the change set, for example because a connection was removed from the agent context. AWS Context keeps it across later status changes, including a curator's decision. Absent when AWS Context gave no reason.
Type: [StatusReason](API_StatusReason.md) object
Required: No

## See Also
<a name="API_ChangeSetSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/ChangeSetSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/ChangeSetSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/ChangeSetSummary)
