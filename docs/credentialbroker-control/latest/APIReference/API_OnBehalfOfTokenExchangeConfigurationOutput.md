---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_OnBehalfOfTokenExchangeConfigurationOutput.html
---

# OnBehalfOfTokenExchangeConfigurationOutput

The provider's on-behalf-of token exchange configuration as stored, with client secrets reported as Secrets Manager ARNs rather than values. Present only when the provider is configured for token exchange.

## Contents
<a name="API_OnBehalfOfTokenExchangeConfigurationOutput_Contents"></a>

 ** subjectTokenSource **   <a name="credentialbrokercontrol-Type-OnBehalfOfTokenExchangeConfigurationOutput-subjectTokenSource"></a>
Where an on-behalf-of token exchange gets the subject token. The token identifying the user the exchanged token will represent. Set exactly one member.
Type: [SubjectTokenSourceConfiguration](API_SubjectTokenSourceConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** tokenExchangeActorConfiguration **   <a name="credentialbrokercontrol-Type-OnBehalfOfTokenExchangeConfigurationOutput-tokenExchangeActorConfiguration"></a>
The actor presented alongside the subject in a token exchange, the party acting on the user's behalf. Omit to send no actor token.
Type: [TokenExchangeActorConfigurationOutput](API_TokenExchangeActorConfigurationOutput.md) object
Required: No

 ** tokenExchangeRequesterConfiguration **   <a name="credentialbrokercontrol-Type-OnBehalfOfTokenExchangeConfigurationOutput-tokenExchangeRequesterConfiguration"></a>
How the provider authenticates to the authorization server when making the token exchange request. Set exactly one member. This is separate from the provider's main client, so an exchange can present a different client than the one used to obtain the subject token.
Type: [TokenExchangeRequesterConfigurationOutput](API_TokenExchangeRequesterConfigurationOutput.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_OnBehalfOfTokenExchangeConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/OnBehalfOfTokenExchangeConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/OnBehalfOfTokenExchangeConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/OnBehalfOfTokenExchangeConfigurationOutput)
