---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_CloudWatchLogsSourceConfig.html
---

# CloudWatchLogsSourceConfig

A CloudWatch Logs source for a dataset generation. Specify either `logGroupNames` or `logGroupNamePrefixes`.

## Contents
<a name="API_CloudWatchLogsSourceConfig_Contents"></a>

 ** serviceNames **   <a name="BedrockAgentCore-Type-CloudWatchLogsSourceConfig-serviceNames"></a>
The service name of the agent, which matches the `service.name` resource attribute in its traces. Specify exactly one.
Type: Array of strings
Array Members: Fixed number of 1 item.
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9._-]+`
Required: Yes

 ** endTime **   <a name="BedrockAgentCore-Type-CloudWatchLogsSourceConfig-endTime"></a>
The end of the time window to read sessions from. The default is the time the generation starts.
Type: Timestamp
Required: No

 ** logGroupNamePrefixes **   <a name="BedrockAgentCore-Type-CloudWatchLogsSourceConfig-logGroupNamePrefixes"></a>
Prefixes of the names of the log groups to read, from 1 to 5. You can't specify this together with `logGroupNames`.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `[.\-_/#A-Za-z0-9]+`
Required: No

 ** logGroupNames **   <a name="BedrockAgentCore-Type-CloudWatchLogsSourceConfig-logGroupNames"></a>
The names of the log groups to read, from 1 to 5. You can't specify this together with `logGroupNamePrefixes`.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Pattern: `[.\-_/#A-Za-z0-9]+`
Required: No

 ** startTime **   <a name="BedrockAgentCore-Type-CloudWatchLogsSourceConfig-startTime"></a>
The start of the time window to read sessions from. The default is 7 days before `endTime`.
Type: Timestamp
Required: No

## See Also
<a name="API_CloudWatchLogsSourceConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/CloudWatchLogsSourceConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/CloudWatchLogsSourceConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/CloudWatchLogsSourceConfig)
