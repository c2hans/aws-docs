---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_ClientAuthenticationConfigurationOutput.html
---

# ClientAuthenticationConfigurationOutput

The client credentials this provider uses to authenticate to its authorization server. The client secret is reported as an AWS Secrets Manager ARN, never as a value.

## Contents
<a name="API_ClientAuthenticationConfigurationOutput_Contents"></a>

 ** clientAuthenticationMethod **   <a name="credentialbrokercontrol-Type-ClientAuthenticationConfigurationOutput-clientAuthenticationMethod"></a>
How a credential provider authenticates itself to its authorization server on token requests. The authorization server decides which methods it accepts, so choose the one it is configured for.
Type: String
Valid Values: `CLIENT_SECRET_BASIC | CLIENT_SECRET_POST | NONE`
Required: No

 ** clientId **   <a name="credentialbrokercontrol-Type-ClientAuthenticationConfigurationOutput-clientId"></a>
OAuth client identifier registered with the authorization server.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: No

 ** clientSecretArn **   <a name="credentialbrokercontrol-Type-ClientAuthenticationConfigurationOutput-clientSecretArn"></a>
The Amazon Resource Name (ARN) of the AWS Secrets Manager secret holding the client secret. Present when clientAuthenticationMethod is CLIENT\_SECRET\_BASIC or CLIENT\_SECRET\_POST; absent for a public client authenticating with NONE.
Type: String
Pattern: `arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):secretsmanager:[a-zA-Z0-9-]{1,64}:[0-9]{12}:secret:[a-zA-Z0-9-_/+=.@!]+`
Required: No

 ** clientSecretJsonKey **   <a name="credentialbrokercontrol-Type-ClientAuthenticationConfigurationOutput-clientSecretJsonKey"></a>
Key to read from the secret's JSON payload. The secret value must be a JSON object, and this key must be present in it; the value stored under the key is used as the credential.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

 ** clientSecretSource **   <a name="credentialbrokercontrol-Type-ClientAuthenticationConfigurationOutput-clientSecretSource"></a>
Whether the client secret is held in a secret the service owns or in one you own.
Type: String
Valid Values: `MANAGED | EXTERNAL`
Required: No

## See Also
<a name="API_ClientAuthenticationConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/ClientAuthenticationConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/ClientAuthenticationConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/ClientAuthenticationConfigurationOutput)
