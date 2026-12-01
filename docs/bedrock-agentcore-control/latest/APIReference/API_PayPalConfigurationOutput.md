---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_PayPalConfigurationOutput.html
---

# PayPalConfigurationOutput

PayPal configuration output, with the ARN of the secret that holds the client secret.

## Contents
<a name="API_PayPalConfigurationOutput_Contents"></a>

 ** clientId **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationOutput-clientId"></a>
The client ID of a PayPal REST app. You create the app in the PayPal Developer Dashboard.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** clientSecretArn **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationOutput-clientSecretArn"></a>
Contains information about a secret in AWS Secrets Manager.
Type: [Secret](API_Secret.md) object
Required: Yes

 ** environment **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationOutput-environment"></a>
The PayPal environment that the REST app belongs to.
+  `LIVE` - The PayPal production environment.
+  `SANDBOX` - The PayPal sandbox environment, for testing.
Type: String
Valid Values: `LIVE | SANDBOX`
Required: Yes

 ** clientSecretJsonKey **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationOutput-clientSecretJsonKey"></a>
The key in the secret's JSON value that holds the client secret. Present only when the secret stores the client secret under a named key.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

 ** clientSecretSource **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationOutput-clientSecretSource"></a>
Where the client secret is stored.
+  `MANAGED` - AgentCore stores the client secret.
+  `EXTERNAL` - The client secret is in your own AWS Secrets Manager secret.
Type: String
Valid Values: `MANAGED | EXTERNAL`
Required: No

## See Also
<a name="API_PayPalConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/PayPalConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/PayPalConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/PayPalConfigurationOutput)
