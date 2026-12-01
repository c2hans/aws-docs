---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_CustomOAuthConfigurationInput.html
---

# CustomOAuthConfigurationInput

Settings for a provider that obtains credentials from an OAuth authorization server the service has no built-in knowledge of. Because nothing can be inferred about the server, `oauthDiscovery` is required so its endpoints are either discovered or stated.

## Contents
<a name="API_CustomOAuthConfigurationInput_Contents"></a>

 ** oauthDiscovery **   <a name="credentialbrokercontrol-Type-CustomOAuthConfigurationInput-oauthDiscovery"></a>
How the authorization server's OAuth endpoints are determined. Set exactly one member: give a discovery URL and let the service fetch the endpoints, or state the endpoints yourself. On reads, this reports the endpoints the service resolved and is using.
Type: [OAuthDiscovery](API_OAuthDiscovery.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** clientAuthenticationConfiguration **   <a name="credentialbrokercontrol-Type-CustomOAuthConfigurationInput-clientAuthenticationConfiguration"></a>
The OAuth client credentials a provider uses to authenticate to its authorization server. Supply this when creating a provider; on update, omit it to leave the existing client unchanged. Any client secret given here is write-only and is never returned on reads.
Type: [ClientAuthenticationConfigurationInput](API_ClientAuthenticationConfigurationInput.md) object
Required: No

 ** onBehalfOfTokenExchangeConfiguration **   <a name="credentialbrokercontrol-Type-CustomOAuthConfigurationInput-onBehalfOfTokenExchangeConfiguration"></a>
Configures on-behalf-of token exchange (RFC 8693) for a credential provider, so the provider can trade a token identifying a user for a token scoped to another audience while preserving that user's identity. Supply this to enable the `TOKEN_EXCHANGE` grant; omit it on update to leave the existing exchange configuration unchanged.
Type: [OnBehalfOfTokenExchangeConfigurationInput](API_OnBehalfOfTokenExchangeConfigurationInput.md) object
Required: No

## See Also
<a name="API_CustomOAuthConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/CustomOAuthConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/CustomOAuthConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/CustomOAuthConfigurationInput)
