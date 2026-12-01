---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_EvaluatorCount.html
---

# EvaluatorCount

A check's count for one evaluator.

## Contents
<a name="API_EvaluatorCount_Contents"></a>

 ** count **   <a name="cloudwatchomni-Type-EvaluatorCount-count"></a>
For regressedScores, the number of cases the target scored worse than the control on this evaluator.
Type: Integer
Required: Yes

 ** evaluatorId **   <a name="cloudwatchomni-Type-EvaluatorCount-evaluatorId"></a>
The ID of the evaluator.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[A-Za-z0-9._:/-]+`
Required: Yes

## See Also
<a name="API_EvaluatorCount_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/EvaluatorCount)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/EvaluatorCount)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/EvaluatorCount)
