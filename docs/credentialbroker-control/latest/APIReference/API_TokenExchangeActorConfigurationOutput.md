---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_TokenExchangeActorConfigurationOutput.html
---

# TokenExchangeActorConfigurationOutput

The actor configuration as stored.

## Contents
<a name="API_TokenExchangeActorConfigurationOutput_Contents"></a>

 ** actorTokenContent **   <a name="credentialbrokercontrol-Type-TokenExchangeActorConfigurationOutput-actorTokenContent"></a>
What the actor token in an on-behalf-of exchange asserts. The actor token identifies the party performing the exchange, as distinct from the user it acts for.
Type: String
Valid Values: `NONE | M2M`
Required: Yes

 ** actorTokenScopes **   <a name="credentialbrokercontrol-Type-TokenExchangeActorConfigurationOutput-actorTokenScopes"></a>
OAuth scopes to request. The authorization server decides which of them it grants, so the issued token may carry fewer.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

## See Also
<a name="API_TokenExchangeActorConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/TokenExchangeActorConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/TokenExchangeActorConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/TokenExchangeActorConfigurationOutput)
