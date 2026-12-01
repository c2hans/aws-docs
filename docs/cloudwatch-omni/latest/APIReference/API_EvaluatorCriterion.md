---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_EvaluatorCriterion.html
---

# EvaluatorCriterion

A condition that a case meets when its score for the evaluator is at least minScore, at most maxScore, or its label is one of passLabels.

## Contents
<a name="API_EvaluatorCriterion_Contents"></a>

 ** evaluatorId **   <a name="cloudwatchomni-Type-EvaluatorCriterion-evaluatorId"></a>
The ID of the evaluator to check. Must be one of the run's evaluators.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[A-Za-z0-9._:/-]+`
Required: Yes

 ** threshold **   <a name="cloudwatchomni-Type-EvaluatorCriterion-threshold"></a>
The minimum score, the maximum score or the passing labels for the evaluator.
Type: [RuleThreshold](API_RuleThreshold.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

## See Also
<a name="API_EvaluatorCriterion_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/EvaluatorCriterion)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/EvaluatorCriterion)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/EvaluatorCriterion)
