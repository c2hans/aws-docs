---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_OnlineEvaluationSourceConfig.html
---

# OnlineEvaluationSourceConfig

An online evaluation source for a dataset generation.

## Contents
<a name="API_OnlineEvaluationSourceConfig_Contents"></a>

 ** onlineEvaluationConfigArn **   <a name="BedrockAgentCore-Type-OnlineEvaluationSourceConfig-onlineEvaluationConfigArn"></a>
The Amazon Resource Name (ARN) of the online evaluation configuration.
Type: String
Pattern: `arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:online-evaluation-config\/[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}`
Required: Yes

 ** endTime **   <a name="BedrockAgentCore-Type-OnlineEvaluationSourceConfig-endTime"></a>
The end of the time window to read sessions from. The default is the time the generation starts.
Type: Timestamp
Required: No

 ** startTime **   <a name="BedrockAgentCore-Type-OnlineEvaluationSourceConfig-startTime"></a>
The start of the time window to read sessions from. The default is 7 days before `endTime`.
Type: Timestamp
Required: No

## See Also
<a name="API_OnlineEvaluationSourceConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/OnlineEvaluationSourceConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/OnlineEvaluationSourceConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/OnlineEvaluationSourceConfig)
