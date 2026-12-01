---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_AssessmentOutcomeEntry.html
---

# AssessmentOutcomeEntry

A compliance score in a time bucket.

## Contents
<a name="API_AssessmentOutcomeEntry_Contents"></a>

 ** controlId **   <a name="assurance-Type-AssessmentOutcomeEntry-controlId"></a>
The control this score is for. Absent at FRAMEWORK level, where the score spans the framework rather than any one control.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: No

 ** outcomePercentage **   <a name="assurance-Type-AssessmentOutcomeEntry-outcomePercentage"></a>
The compliance score, from 0 to 100.
Type: Float
Required: No

## See Also
<a name="API_AssessmentOutcomeEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/AssessmentOutcomeEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/AssessmentOutcomeEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/AssessmentOutcomeEntry)
