---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_AmazonPayConfigurationInput.html
---

# AmazonPayConfigurationInput

Amazon Pay configuration. The merchant grants AgentCore access to its Amazon Pay account in Seller Central, and then provides its merchant ID, store ID, and authorization token.

## Contents
<a name="API_AmazonPayConfigurationInput_Contents"></a>

 ** amazonPayRegion **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationInput-amazonPayRegion"></a>
The Amazon Pay region that the merchant's authorization token belongs to. AgentCore uses it to select the Amazon Pay API endpoint.
+  `NA` - North America.
+  `EU` - Europe.
Type: String
Valid Values: `NA | EU`
Required: Yes

 ** environment **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationInput-environment"></a>
The Amazon Pay environment of the merchant account.
+  `LIVE` - The Amazon Pay production environment.
+  `SANDBOX` - The Amazon Pay sandbox environment, for testing.
Type: String
Valid Values: `LIVE | SANDBOX`
Required: Yes

 ** merchantId **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationInput-merchantId"></a>
The Amazon Pay merchant ID (Seller ID) of the merchant account.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Z0-9]+`
Required: Yes

 ** storeId **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationInput-storeId"></a>
The Amazon Pay client store ID of the merchant's store.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9._-]+`
Required: Yes

 ** authorizationToken **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationInput-authorizationToken"></a>
The authorization token, provided inline: either the MWS authorization token from the Seller Central grant or a delegated authorization token. AgentCore stores it for you. Mutually exclusive with `authorizationTokenConfig`.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 8192.
Pattern: `[A-Za-z0-9+/=._\-]*`
Required: No

 ** authorizationTokenConfig **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationInput-authorizationTokenConfig"></a>
Contains a reference to a secret stored in AWS Secrets Manager.
Type: [SecretReference](API_SecretReference.md) object
Required: No

 ** authorizationTokenSource **   <a name="bedrockagentcorecontrol-Type-AmazonPayConfigurationInput-authorizationTokenSource"></a>
Where the authorization token is stored. If you provide `authorizationToken` and omit this field, `MANAGED` is used.
+  `MANAGED` - AgentCore stores the authorization token that you provide in `authorizationToken`.
+  `EXTERNAL` - The authorization token is in your own AWS Secrets Manager secret, referenced by `authorizationTokenConfig`.
Type: String
Valid Values: `MANAGED | EXTERNAL`
Required: No

## See Also
<a name="API_AmazonPayConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/AmazonPayConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/AmazonPayConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/AmazonPayConfigurationInput)
