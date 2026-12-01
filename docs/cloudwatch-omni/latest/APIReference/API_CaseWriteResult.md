---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_CaseWriteResult.html
---

# CaseWriteResult

The result of writing one case with PutExperimentRunResults.

## Contents
<a name="API_CaseWriteResult_Contents"></a>

 ** caseId **   <a name="cloudwatchomni-Type-CaseWriteResult-caseId"></a>
The ID of the case that was written.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_.:/-]+`
Required: Yes

 ** status **   <a name="cloudwatchomni-Type-CaseWriteResult-status"></a>
The status of the case, derived from its scores and the run's rule, if the run has one.
Type: String
Valid Values: `PASSED | FAILED | COMPLETED | TARGET_ERROR | TIMED_OUT | NOT_SCORED | NOT_RUN`
Required: Yes

 ** statusReason **   <a name="cloudwatchomni-Type-CaseWriteResult-statusReason"></a>
The reason for the status. Present only for statuses that have a reason.
Type: String
Valid Values: `TARGET_INVOKE_ERROR | TARGET_RESPONSE_INVALID | TURN_TIME_LIMIT | RUN_STOPPED | SCORING_THROTTLED | SCORING_ERROR | EVALUATOR_ERROR | SPANS_MISSING`
Required: No

## See Also
<a name="API_CaseWriteResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/CaseWriteResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/CaseWriteResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/CaseWriteResult)
