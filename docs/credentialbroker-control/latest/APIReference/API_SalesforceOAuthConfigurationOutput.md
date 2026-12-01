---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_SalesforceOAuthConfigurationOutput.html
---

# SalesforceOAuthConfigurationOutput

A Salesforce provider's stored configuration.

## Contents
<a name="API_SalesforceOAuthConfigurationOutput_Contents"></a>

 ** clientAuthenticationConfiguration **   <a name="credentialbrokercontrol-Type-SalesforceOAuthConfigurationOutput-clientAuthenticationConfiguration"></a>
The client credentials this provider uses to authenticate to its authorization server. The client secret is reported as an AWS Secrets Manager ARN, never as a value.
Type: [ClientAuthenticationConfigurationOutput](API_ClientAuthenticationConfigurationOutput.md) object
Required: No

 ** oauthDiscovery **   <a name="credentialbrokercontrol-Type-SalesforceOAuthConfigurationOutput-oauthDiscovery"></a>
How the authorization server's OAuth endpoints are determined. Set exactly one member: give a discovery URL and let the service fetch the endpoints, or state the endpoints yourself. On reads, this reports the endpoints the service resolved and is using.
Type: [OAuthDiscovery](API_OAuthDiscovery.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** onBehalfOfTokenExchangeConfiguration **   <a name="credentialbrokercontrol-Type-SalesforceOAuthConfigurationOutput-onBehalfOfTokenExchangeConfiguration"></a>
The provider's on-behalf-of token exchange configuration as stored, with client secrets reported as Secrets Manager ARNs rather than values. Present only when the provider is configured for token exchange.
Type: [OnBehalfOfTokenExchangeConfigurationOutput](API_OnBehalfOfTokenExchangeConfigurationOutput.md) object
Required: No

## See Also
<a name="API_SalesforceOAuthConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/SalesforceOAuthConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/SalesforceOAuthConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/SalesforceOAuthConfigurationOutput)
