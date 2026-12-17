---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_AgentInsightStoreEncryptionConfiguration.html
---

# AgentInsightStoreEncryptionConfiguration

Contains the encryption mode and key configuration used to encrypt new Agent Insights in an Agent Insight Store.

## Contents
<a name="API_AgentInsightStoreEncryptionConfiguration_Contents"></a>

 ** mode **   <a name="bedrockagentcorecontrol-Type-AgentInsightStoreEncryptionConfiguration-mode"></a>
Specifies the encryption mode used to protect new Agent Insights.
Type: String
Valid Values: `AWS_OWNED_KMS_KEY | CUSTOMER_MANAGED_KMS`
Required: Yes

 ** kmsKeyArn **   <a name="bedrockagentcorecontrol-Type-AgentInsightStoreEncryptionConfiguration-kmsKeyArn"></a>
Specifies the Amazon Resource Name (ARN) of the customer managed AWS KMS key that you use to encrypt new Agent Insights. This field is required when `mode` is `CUSTOMER_MANAGED_KMS` and cannot be specified when `mode` is `AWS_OWNED_KMS_KEY`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws(|-cn|-us-gov):kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}`
Required: No

## See Also
<a name="API_AgentInsightStoreEncryptionConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/AgentInsightStoreEncryptionConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/AgentInsightStoreEncryptionConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/AgentInsightStoreEncryptionConfiguration)
