---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_AgentInsightSummary.html
---

# AgentInsightSummary

Contains summary information about an Amazon Bedrock AgentCore Agent Insight, including its label, description, and creation time. This structure is returned by `ListAgentInsights`; use `GetAgentInsight` to retrieve the sample sessions and root causes for a specific insight.

## Contents
<a name="API_AgentInsightSummary_Contents"></a>

 ** agentInsightId **   <a name="BedrockAgentCore-Type-AgentInsightSummary-agentInsightId"></a>
The unique identifier of the Agent Insight.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** applicationName **   <a name="BedrockAgentCore-Type-AgentInsightSummary-applicationName"></a>
The application that the Agent Insight belongs to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** archiveStatus **   <a name="BedrockAgentCore-Type-AgentInsightSummary-archiveStatus"></a>
Specifies whether the Agent Insight is active or archived. Valid values:
+  `ACTIVE` - The insight is currently active.
+  `ARCHIVED` - The insight has been archived.
Type: String
Valid Values: `ACTIVE | ARCHIVED`
Required: Yes

 ** createdAt **   <a name="BedrockAgentCore-Type-AgentInsightSummary-createdAt"></a>
The date and time when the Agent Insight was first created.
Type: Timestamp
Required: Yes

 ** customerMetadataStatus **   <a name="BedrockAgentCore-Type-AgentInsightSummary-customerMetadataStatus"></a>
Specifies whether customer-encrypted metadata is available for the Agent Insight.
Type: String
Valid Values: `AVAILABLE | CUSTOMER_KEY_UNAVAILABLE | UNAVAILABLE`
Required: Yes

 ** description **   <a name="BedrockAgentCore-Type-AgentInsightSummary-description"></a>
A generated description of the Agent Insight that explains the detected pattern and its observed behavior across sessions.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4000.
Required: Yes

 ** name **   <a name="BedrockAgentCore-Type-AgentInsightSummary-name"></a>
A generated display label for the Agent Insight. This is a human-readable summary of the detected pattern, not an identifier.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 200.
Required: Yes

 ** type **   <a name="BedrockAgentCore-Type-AgentInsightSummary-type"></a>
The type of insight.
Type: String
Valid Values: `FAILURE`
Required: Yes

 ** updatedAt **   <a name="BedrockAgentCore-Type-AgentInsightSummary-updatedAt"></a>
The date and time when the Agent Insight was last updated.
Type: Timestamp
Required: Yes

 ** affectedSessionCount **   <a name="BedrockAgentCore-Type-AgentInsightSummary-affectedSessionCount"></a>
The number of sessions affected by the insight pattern.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** batchEvaluationId **   <a name="BedrockAgentCore-Type-AgentInsightSummary-batchEvaluationId"></a>
The unique identifier for a batch evaluation.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}`
Required: No

 ** lastSeenAt **   <a name="BedrockAgentCore-Type-AgentInsightSummary-lastSeenAt"></a>
The most recent date and time when the insight pattern was observed.
Type: Timestamp
Required: No

## See Also
<a name="API_AgentInsightSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/AgentInsightSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/AgentInsightSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/AgentInsightSummary)
