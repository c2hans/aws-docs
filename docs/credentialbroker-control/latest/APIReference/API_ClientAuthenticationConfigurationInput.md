---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_ClientAuthenticationConfigurationInput.html
---

# ClientAuthenticationConfigurationInput

The OAuth client credentials a provider uses to authenticate to its authorization server. Supply this when creating a provider; on update, omit it to leave the existing client unchanged. Any client secret given here is write-only and is never returned on reads.

## Contents
<a name="API_ClientAuthenticationConfigurationInput_Contents"></a>

 ** clientId **   <a name="credentialbrokercontrol-Type-ClientAuthenticationConfigurationInput-clientId"></a>
OAuth client identifier registered with the authorization server.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

 ** clientAuthenticationMethod **   <a name="credentialbrokercontrol-Type-ClientAuthenticationConfigurationInput-clientAuthenticationMethod"></a>
How the client authenticates to its authorization server. Optional: when omitted, the service defaults to CLIENT\_SECRET\_BASIC. CLIENT\_SECRET\_BASIC and CLIENT\_SECRET\_POST both require a clientSecret; NONE is a public client that sends no secret.
Type: String
Valid Values: `CLIENT_SECRET_BASIC | CLIENT_SECRET_POST | NONE`
Required: No

 ** clientSecret **   <a name="credentialbrokercontrol-Type-ClientAuthenticationConfigurationInput-clientSecret"></a>
The client secret, supplied either as a value for the service to store or as a reference to a secret you own. Required when clientAuthenticationMethod is CLIENT\_SECRET\_BASIC or CLIENT\_SECRET\_POST, and must be omitted when it is NONE.
Type: [ClientSecretInput](API_ClientSecretInput.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_ClientAuthenticationConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/ClientAuthenticationConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/ClientAuthenticationConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/ClientAuthenticationConfigurationInput)
