---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CaseEvaluatorResult.html
---

# CaseEvaluatorResult

One evaluator's result for a case: a score or label, or an error.

## Contents
<a name="API_CaseEvaluatorResult_Contents"></a>

 ** evaluatorId **   <a name="cloudwatchomni-Type-CaseEvaluatorResult-evaluatorId"></a>
The ID of the evaluator that produced this result. Must be one of the run's evaluators.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[A-Za-z0-9._:/-]+`
Required: Yes

 ** error **   <a name="cloudwatchomni-Type-CaseEvaluatorResult-error"></a>
The error, when the evaluator produced no result for the case. Cannot be set together with score or label.
Type: [ScoringError](API_ScoringError.md) object
Required: No

 ** explanation **   <a name="cloudwatchomni-Type-CaseEvaluatorResult-explanation"></a>
The evaluator's explanation of the result. Truncated above 4 KB, in which case explanationTruncated is true.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 262144.
Required: No

 ** explanationTruncated **   <a name="cloudwatchomni-Type-CaseEvaluatorResult-explanationTruncated"></a>
Whether explanation was truncated.
Type: Boolean
Required: No

 ** label **   <a name="cloudwatchomni-Type-CaseEvaluatorResult-label"></a>
The categorical label the evaluator assigned to the case.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]+`
Required: No

 ** score **   <a name="cloudwatchomni-Type-CaseEvaluatorResult-score"></a>
The numeric score, a finite number from -1e9 to 1e9. The service keeps up to 12 decimal places.
Type: Double
Required: No

## See Also
<a name="API_CaseEvaluatorResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/CaseEvaluatorResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/CaseEvaluatorResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/CaseEvaluatorResult)
