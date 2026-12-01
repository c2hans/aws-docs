---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_BatchEvaluationProgress.html
---

# BatchEvaluationProgress

Progress of the AgentCore batch evaluation for a hosted run.

## Contents
<a name="API_BatchEvaluationProgress_Contents"></a>

 ** batchEvaluationArn **   <a name="cloudwatchomni-Type-BatchEvaluationProgress-batchEvaluationArn"></a>
The ARN of the AgentCore batch evaluation that runs the hosted run. Absent until AgentCore accepts the start of the hosted run.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws[a-z-]*:.*`
Required: No

 ** sessionsCompleted **   <a name="cloudwatchomni-Type-BatchEvaluationProgress-sessionsCompleted"></a>
The number of sessions that have completed.
Type: Integer
Required: No

 ** sessionsFailed **   <a name="cloudwatchomni-Type-BatchEvaluationProgress-sessionsFailed"></a>
The number of sessions that failed.
Type: Integer
Required: No

 ** sessionsIgnored **   <a name="cloudwatchomni-Type-BatchEvaluationProgress-sessionsIgnored"></a>
The number of sessions the batch evaluation ignored.
Type: Integer
Required: No

 ** sessionsInProgress **   <a name="cloudwatchomni-Type-BatchEvaluationProgress-sessionsInProgress"></a>
The number of sessions in progress.
Type: Integer
Required: No

 ** totalSessions **   <a name="cloudwatchomni-Type-BatchEvaluationProgress-totalSessions"></a>
The total number of sessions in the batch evaluation.
Type: Integer
Required: No

## See Also
<a name="API_BatchEvaluationProgress_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/BatchEvaluationProgress)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/BatchEvaluationProgress)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/BatchEvaluationProgress)
