---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_AgentInsightStoreSummary.html
---

# AgentInsightStoreSummary

Contains summary information about an Agent Insight Store.

## Contents
<a name="API_AgentInsightStoreSummary_Contents"></a>

 ** agentInsightStoreArn **   <a name="bedrockagentcorecontrol-Type-AgentInsightStoreSummary-agentInsightStoreArn"></a>
The Amazon Resource Name (ARN) of the Agent Insight Store.
Type: String
Pattern: `arn:aws(-[a-z]+)*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:agent-insight-store\/[a-z0-9-]{1,64}`
Required: Yes

 ** agentInsightStoreId **   <a name="bedrockagentcorecontrol-Type-AgentInsightStoreSummary-agentInsightStoreId"></a>
The unique identifier of the Agent Insight Store.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9-]+`
Required: Yes

 ** createdAt **   <a name="bedrockagentcorecontrol-Type-AgentInsightStoreSummary-createdAt"></a>
The date and time when the Agent Insight Store was created.
Type: Timestamp
Required: Yes

 ** enablementStatus **   <a name="bedrockagentcorecontrol-Type-AgentInsightStoreSummary-enablementStatus"></a>
Specifies whether the Agent Insight Store accepts new Agent Insights. The default value is enabled.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** encryptionConfiguration **   <a name="bedrockagentcorecontrol-Type-AgentInsightStoreSummary-encryptionConfiguration"></a>
Specifies the encryption mode and key configuration that encrypts new Agent Insights and protects the data at rest.
Type: [AgentInsightStoreEncryptionConfiguration](API_AgentInsightStoreEncryptionConfiguration.md) object
Required: Yes

 ** status **   <a name="bedrockagentcorecontrol-Type-AgentInsightStoreSummary-status"></a>
The current lifecycle status of the Agent Insight Store. Valid values:
ACTIVE
The store is available.
UPDATING
The service is applying a requested change.
INACTIVE
The store does not accept new Agent Insights.
ERROR
The store requires intervention.
Type: String
Valid Values: `ACTIVE | UPDATING | INACTIVE | ERROR`
Required: Yes

 ** updatedAt **   <a name="bedrockagentcorecontrol-Type-AgentInsightStoreSummary-updatedAt"></a>
The date and time when the Agent Insight Store was last updated.
Type: Timestamp
Required: Yes

## See Also
<a name="API_AgentInsightStoreSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/AgentInsightStoreSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/AgentInsightStoreSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/AgentInsightStoreSummary)
