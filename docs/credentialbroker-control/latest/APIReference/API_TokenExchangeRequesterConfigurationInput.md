---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_TokenExchangeRequesterConfigurationInput.html
---

# TokenExchangeRequesterConfigurationInput

How the provider authenticates to the authorization server when making the token exchange request. Set exactly one member. This is separate from the provider's main client, so an exchange can present a different client than the one used to obtain the subject token.

## Contents
<a name="API_TokenExchangeRequesterConfigurationInput_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** noClient **   <a name="credentialbrokercontrol-Type-TokenExchangeRequesterConfigurationInput-noClient"></a>
Send no client credentials on the exchange request. Takes no parameters.
Type: Structure
Required: No

 ** requesterClientAuthenticationConfiguration **   <a name="credentialbrokercontrol-Type-TokenExchangeRequesterConfigurationInput-requesterClientAuthenticationConfiguration"></a>
Authenticate the exchange request with these client credentials.
Type: [ClientAuthenticationConfigurationInput](API_ClientAuthenticationConfigurationInput.md) object
Required: No

## See Also
<a name="API_TokenExchangeRequesterConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/TokenExchangeRequesterConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/TokenExchangeRequesterConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/TokenExchangeRequesterConfigurationInput)
