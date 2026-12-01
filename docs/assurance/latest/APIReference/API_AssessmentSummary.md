---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_AssessmentSummary.html
---

# AssessmentSummary

Summary view of an assessment in list results.

## Contents
<a name="API_AssessmentSummary_Contents"></a>

 ** assessmentId **   <a name="assurance-Type-AssessmentSummary-assessmentId"></a>
The identifier of the assessment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-_]*`
Required: Yes

 ** controlId **   <a name="assurance-Type-AssessmentSummary-controlId"></a>
The control identifier. Optional. If omitted, the operation applies to the full framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: Yes

 ** createdAt **   <a name="assurance-Type-AssessmentSummary-createdAt"></a>
The timestamp when the assessment was created.
Type: Timestamp
Required: Yes

 ** framework **   <a name="assurance-Type-AssessmentSummary-framework"></a>
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: Yes

 ** frameworkVersion **   <a name="assurance-Type-AssessmentSummary-frameworkVersion"></a>
The version of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

 ** project **   <a name="assurance-Type-AssessmentSummary-project"></a>
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

 ** outcomePercentage **   <a name="assurance-Type-AssessmentSummary-outcomePercentage"></a>
The numeric percentage score of the assessment outcome.
Type: Float
Required: No

 ** status **   <a name="assurance-Type-AssessmentSummary-status"></a>
The canonical state of the assessment.
Type: String
Valid Values: `SCHEDULED | IN_PROGRESS | NEEDS_ATTENTION | FINISHED | NOT_APPLICABLE | ERROR | USER_ERROR`
Required: No

 ** trigger **   <a name="assurance-Type-AssessmentSummary-trigger"></a>
The event that started the assessment: `SCHEDULE`, `DETECTED_CHANGE`, or `USER_ACTION`. This field is empty for assessments that ran before this value was available, or if the value isn't available for your account.
Type: String
Valid Values: `SCHEDULE | DETECTED_CHANGE | USER_ACTION`
Required: No

 ** updatedAt **   <a name="assurance-Type-AssessmentSummary-updatedAt"></a>
The timestamp when the assessment was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_AssessmentSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/AssessmentSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/AssessmentSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/AssessmentSummary)
