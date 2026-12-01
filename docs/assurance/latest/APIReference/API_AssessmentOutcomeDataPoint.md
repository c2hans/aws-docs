---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_AssessmentOutcomeDataPoint.html
---

# AssessmentOutcomeDataPoint

The compliance scores for one time bucket.

## Contents
<a name="API_AssessmentOutcomeDataPoint_Contents"></a>

 ** outcomes **   <a name="assurance-Type-AssessmentOutcomeDataPoint-outcomes"></a>
The scores in the bucket. At `FRAMEWORK` aggregation, this list contains one entry with no `controlId`. At `CONTROL` aggregation, it contains one entry for each control that has a score in the bucket, in ascending order of control ID. The list is never empty.
Type: Array of [AssessmentOutcomeEntry](API_AssessmentOutcomeEntry.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.
Required: Yes

 ** timestamp **   <a name="assurance-Type-AssessmentOutcomeDataPoint-timestamp"></a>
The start of the bucket that the point covers. When the response is the most recent score, this is the time of the assessment that produced the score.
Type: Timestamp
Required: Yes

## See Also
<a name="API_AssessmentOutcomeDataPoint_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/AssessmentOutcomeDataPoint)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/AssessmentOutcomeDataPoint)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/AssessmentOutcomeDataPoint)
