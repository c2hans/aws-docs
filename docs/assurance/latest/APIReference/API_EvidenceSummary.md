---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_EvidenceSummary.html
---

# EvidenceSummary

Summary view of an evidence item in list results.

## Contents
<a name="API_EvidenceSummary_Contents"></a>

 ** evidenceId **   <a name="assurance-Type-EvidenceSummary-evidenceId"></a>
The unique identifier of the evidence item.
Type: String
Required: Yes

 ** title **   <a name="assurance-Type-EvidenceSummary-title"></a>
The human-readable title of the evidence.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** version **   <a name="assurance-Type-EvidenceSummary-version"></a>
The version number of the evidence.
Type: Integer
Required: Yes

 ** connectionType **   <a name="assurance-Type-EvidenceSummary-connectionType"></a>
The environment connection type used to read this reference evidence. Absent for direct uploads.
Type: String
Valid Values: `s3 | github | sharepoint`
Required: No

 ** createdAt **   <a name="assurance-Type-EvidenceSummary-createdAt"></a>
The timestamp when the evidence was created.
Type: Timestamp
Required: No

 ** lastAutoAnalysisStartedAt **   <a name="assurance-Type-EvidenceSummary-lastAutoAnalysisStartedAt"></a>
The time when the most recent automatic linking analysis of this evidence version started. For the result, see `status`. This field is absent if no analysis of this version has started.
Type: Timestamp
Required: No

 ** linkedControls **   <a name="assurance-Type-EvidenceSummary-linkedControls"></a>
The controls this evidence is linked to.
Type: Array of [ControlReferenceDetail](API_ControlReferenceDetail.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** linkMode **   <a name="assurance-Type-EvidenceSummary-linkMode"></a>
The auto-linking mode in effect for the evidence. AWS Assurance sets it when you add the evidence, or sets it to `AUTO` when you start a new analysis with `UpdateEvidence`.
Type: String
Valid Values: `AUTO | MANUAL | DISABLED`
Required: No

 ** project **   <a name="assurance-Type-EvidenceSummary-project"></a>
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: No

 ** purpose **   <a name="assurance-Type-EvidenceSummary-purpose"></a>
What the evidence is for. AWS Assurance sets the purpose when you add the evidence.
Type: String
Valid Values: `CONTROL_EVIDENCE | SCAN_EVIDENCE | FRAMEWORK_SOURCE`
Required: No

 ** status **   <a name="assurance-Type-EvidenceSummary-status"></a>
The current status of the evidence item.
Type: String
Valid Values: `VALID | SCANNING | QUARANTINED | SCAN_FAILED | NOT_AUTO_ANALYZED | VALID_AUTO_ANALYZED`
Required: No

 ** updatedAt **   <a name="assurance-Type-EvidenceSummary-updatedAt"></a>
The timestamp when the evidence was last updated.
Type: Timestamp
Required: No

 ** uploadedBy **   <a name="assurance-Type-EvidenceSummary-uploadedBy"></a>
The principal that supplied this evidence.
Type: String
Required: No

## See Also
<a name="API_EvidenceSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/EvidenceSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/EvidenceSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/EvidenceSummary)
