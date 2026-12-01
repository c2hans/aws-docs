---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_PayPalConfigurationInput.html
---

# PayPalConfigurationInput

PayPal configuration: the client ID and client secret of the merchant's own PayPal REST app, which you create in the PayPal Developer Dashboard. AgentCore uses them to get a short-lived OAuth 2.0 access token when you request a payment token.

## Contents
<a name="API_PayPalConfigurationInput_Contents"></a>

 ** clientId **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationInput-clientId"></a>
The client ID of a PayPal REST app. You create the app in the PayPal Developer Dashboard.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** environment **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationInput-environment"></a>
The PayPal environment that the REST app belongs to.
+  `LIVE` - The PayPal production environment.
+  `SANDBOX` - The PayPal sandbox environment, for testing.
Type: String
Valid Values: `LIVE | SANDBOX`
Required: Yes

 ** clientSecret **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationInput-clientSecret"></a>
The client secret of a PayPal REST app.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Pattern: `[A-Za-z0-9+/=\-_]*`
Required: No

 ** clientSecretConfig **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationInput-clientSecretConfig"></a>
Contains a reference to a secret stored in AWS Secrets Manager.
Type: [SecretReference](API_SecretReference.md) object
Required: No

 ** clientSecretSource **   <a name="bedrockagentcorecontrol-Type-PayPalConfigurationInput-clientSecretSource"></a>
Where the client secret is stored. If you provide `clientSecret` and omit this field, `MANAGED` is used.
+  `MANAGED` - AgentCore stores the client secret that you provide in `clientSecret`.
+  `EXTERNAL` - The client secret is in your own AWS Secrets Manager secret, referenced by `clientSecretConfig`.
Type: String
Valid Values: `MANAGED | EXTERNAL`
Required: No

## See Also
<a name="API_PayPalConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/PayPalConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/PayPalConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/PayPalConfigurationInput)
