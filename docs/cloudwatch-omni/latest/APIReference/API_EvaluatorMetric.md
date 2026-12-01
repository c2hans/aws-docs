---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_EvaluatorMetric.html
---

# EvaluatorMetric

Statistics for one of the run's evaluators across the run's cases.

## Contents
<a name="API_EvaluatorMetric_Contents"></a>

 ** evaluatorId **   <a name="cloudwatchomni-Type-EvaluatorMetric-evaluatorId"></a>
The ID of the evaluator.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[A-Za-z0-9._:/-]+`
Required: Yes

 ** average **   <a name="cloudwatchomni-Type-EvaluatorMetric-average"></a>
The average score across the scored cases, for a numeric evaluator.
Type: Double
Required: No

 ** labelCounts **   <a name="cloudwatchomni-Type-EvaluatorMetric-labelCounts"></a>
The number of cases with each label, for a categorical evaluator.
Type: String to integer map
Map Entries: Minimum number of 0 items. Maximum number of 17 items.
Key Length Constraints: Minimum length of 1. Maximum length of 256.
Key Pattern: `[^\p{C}]+`
Required: No

 ** max **   <a name="cloudwatchomni-Type-EvaluatorMetric-max"></a>
The highest score across the scored cases, for a numeric evaluator.
Type: Double
Required: No

 ** min **   <a name="cloudwatchomni-Type-EvaluatorMetric-min"></a>
The lowest score across the scored cases, for a numeric evaluator.
Type: Double
Required: No

 ** passedCount **   <a name="cloudwatchomni-Type-EvaluatorMetric-passedCount"></a>
The number of cases that met the rule's criterion for this evaluator. Runs with a rule only.
Type: Integer
Required: No

 ** scoredCount **   <a name="cloudwatchomni-Type-EvaluatorMetric-scoredCount"></a>
The number of cases the evaluator scored.
Type: Integer
Required: No

## See Also
<a name="API_EvaluatorMetric_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/EvaluatorMetric)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/EvaluatorMetric)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/EvaluatorMetric)
