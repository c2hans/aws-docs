---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_TokenExchangeRequesterConfigurationOutput.html
---

# TokenExchangeRequesterConfigurationOutput

The exchange request's client authentication as stored, with any client secret reported as a Secrets Manager ARN rather than a value.

## Contents
<a name="API_TokenExchangeRequesterConfigurationOutput_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** noClient **   <a name="credentialbrokercontrol-Type-TokenExchangeRequesterConfigurationOutput-noClient"></a>
No client credentials are sent on the exchange request. Takes no parameters.
Type: Structure
Required: No

 ** requesterClientAuthenticationConfiguration **   <a name="credentialbrokercontrol-Type-TokenExchangeRequesterConfigurationOutput-requesterClientAuthenticationConfiguration"></a>
The client credentials used to authenticate the exchange request.
Type: [ClientAuthenticationConfigurationOutput](API_ClientAuthenticationConfigurationOutput.md) object
Required: No

## See Also
<a name="API_TokenExchangeRequesterConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/TokenExchangeRequesterConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/TokenExchangeRequesterConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/TokenExchangeRequesterConfigurationOutput)
