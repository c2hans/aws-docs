---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_TraceSourceConfig.html
---

# TraceSourceConfig

Where a dataset generation reads sessions from. Specify exactly one source.

## Contents
<a name="API_TraceSourceConfig_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** batchEvaluation **   <a name="BedrockAgentCore-Type-TraceSourceConfig-batchEvaluation"></a>
Reads sessions, with their evaluation results, from a batch evaluation.
Type: [BatchEvaluationSourceConfig](API_BatchEvaluationSourceConfig.md) object
Required: No

 ** cloudWatchLogs **   <a name="BedrockAgentCore-Type-TraceSourceConfig-cloudWatchLogs"></a>
Reads sessions from CloudWatch Logs log groups.
Type: [CloudWatchLogsSourceConfig](API_CloudWatchLogsSourceConfig.md) object
Required: No

 ** onlineEvaluation **   <a name="BedrockAgentCore-Type-TraceSourceConfig-onlineEvaluation"></a>
Reads sessions, with their evaluation results, from an online evaluation configuration.
Type: [OnlineEvaluationSourceConfig](API_OnlineEvaluationSourceConfig.md) object
Required: No

## See Also
<a name="API_TraceSourceConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/TraceSourceConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/TraceSourceConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/TraceSourceConfig)
