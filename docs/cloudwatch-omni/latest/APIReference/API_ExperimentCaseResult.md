---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ExperimentCaseResult.html
---

# ExperimentCaseResult

The result of running and scoring one dataset case in a run, as reported with PutExperimentRunResults.

## Contents
<a name="API_ExperimentCaseResult_Contents"></a>

 ** caseId **   <a name="cloudwatchomni-Type-ExperimentCaseResult-caseId"></a>
The ID of the dataset case. Each case can appear at most once in a request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_.:/-]+`
Required: Yes

 ** executionStatus **   <a name="cloudwatchomni-Type-ExperimentCaseResult-executionStatus"></a>
The outcome of running the case against the target, before scoring.
Type: String
Valid Values: `COMPLETED | TARGET_ERROR | TIMED_OUT | NOT_RUN`
Required: Yes

 ** evaluators **   <a name="cloudwatchomni-Type-ExperimentCaseResult-evaluators"></a>
The evaluator results for the case, up to 20. Each entry refers to one of the run's evaluators.
Type: Array of [CaseEvaluatorResult](API_CaseEvaluatorResult.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: No

 ** sessionId **   <a name="cloudwatchomni-Type-ExperimentCaseResult-sessionId"></a>
The ID of the session in which the target ran the case.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[^\p{C}]+`
Required: No

 ** statusReason **   <a name="cloudwatchomni-Type-ExperimentCaseResult-statusReason"></a>
The reason for the execution status. Required when executionStatus is TARGET\_ERROR or TIMED\_OUT, optional for NOT\_RUN, and absent for COMPLETED.
Type: String
Valid Values: `TARGET_INVOKE_ERROR | TARGET_RESPONSE_INVALID | TURN_TIME_LIMIT | RUN_STOPPED | SCORING_THROTTLED | SCORING_ERROR | EVALUATOR_ERROR | SPANS_MISSING`
Required: No

 ** turns **   <a name="cloudwatchomni-Type-ExperimentCaseResult-turns"></a>
The turns of the case, up to 50, in the order they ran.
Type: Array of [CaseTurn](API_CaseTurn.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

## See Also
<a name="API_ExperimentCaseResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ExperimentCaseResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ExperimentCaseResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ExperimentCaseResult)
