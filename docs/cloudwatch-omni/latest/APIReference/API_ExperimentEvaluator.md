---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentEvaluator.html
---

# ExperimentEvaluator

An evaluator that a run is scored with.

## Contents
<a name="API_ExperimentEvaluator_Contents"></a>

 ** evaluatorId **   <a name="cloudwatchomni-Type-ExperimentEvaluator-evaluatorId"></a>
The ID of the evaluator, unique among the run's evaluators. The run's rule and case results refer to the evaluator by this ID.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[A-Za-z0-9._:/-]+`
Required: Yes

 ** ratingScale **   <a name="cloudwatchomni-Type-ExperimentEvaluator-ratingScale"></a>
The kind of result the evaluator produces. Must be NUMERIC when the run's rule has an evaluatorAverage gate on this evaluator. When set, a case criterion's threshold must match it: minScore or maxScore for NUMERIC, passLabels for CATEGORICAL.
Type: String
Valid Values: `NUMERIC | CATEGORICAL`
Required: No

 ** scoreDirection **   <a name="cloudwatchomni-Type-ExperimentEvaluator-scoreDirection"></a>
Whether a higher or a lower score is better for the evaluator. The default is HIGHER\_IS\_BETTER. A case criterion and an evaluatorAverage gate on this evaluator must follow it: minScore and min for HIGHER\_IS\_BETTER, maxScore and max for LOWER\_IS\_BETTER. When the run is compared with a control, a score that moves the other way counts as a regression. Not valid when ratingScale is CATEGORICAL.
Type: String
Valid Values: `HIGHER_IS_BETTER | LOWER_IS_BETTER`
Required: No

## See Also
<a name="API_ExperimentEvaluator_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentEvaluator)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentEvaluator)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentEvaluator)
