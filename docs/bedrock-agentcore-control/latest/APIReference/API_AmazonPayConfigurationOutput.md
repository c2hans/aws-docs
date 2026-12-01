---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_AmazonPayConfigurationOutput.html
---

# AmazonPayConfigurationOutput

Amazon Pay configuration output, with the ARN of the secret that holds the authorization token.

## Contents
<a name="API_AmazonPayConfigurationOutput_Contents"></a>

 ** authorizationTokenArn **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationOutput-authorizationTokenArn"></a>
Contains information about a secret in AWS Secrets Manager.
Type: [Secret](API_Secret.md) object
Required: Yes

 ** environment **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationOutput-environment"></a>
The Amazon Pay environment of the merchant account.
+  `LIVE` - The Amazon Pay production environment.
+  `SANDBOX` - The Amazon Pay sandbox environment, for testing.
Type: String
Valid Values: `LIVE | SANDBOX`
Required: Yes

 ** merchantId **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationOutput-merchantId"></a>
The Amazon Pay merchant ID (Seller ID) of the merchant account.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Z0-9]+`
Required: Yes

 ** storeId **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationOutput-storeId"></a>
The Amazon Pay client store ID of the merchant's store.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9._-]+`
Required: Yes

 ** amazonPayRegion **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationOutput-amazonPayRegion"></a>
The Amazon Pay region that the merchant's authorization token belongs to.
+  `NA` - North America.
+  `EU` - Europe.
Type: String
Valid Values: `NA | EU`
Required: No

 ** authorizationTokenJsonKey **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationOutput-authorizationTokenJsonKey"></a>
The key in the secret's JSON value that holds the authorization token. Present only when the secret stores the authorization token under a named key.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

 ** authorizationTokenSource **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationOutput-authorizationTokenSource"></a>
Where the authorization token is stored.
+  `MANAGED` - AgentCore stores the authorization token.
+  `EXTERNAL` - The authorization token is in your own AWS Secrets Manager secret.
Type: String
Valid Values: `MANAGED | EXTERNAL`
Required: No

## See Also
<a name="API_AmazonPayConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/AmazonPayConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/AmazonPayConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/AmazonPayConfigurationOutput)
