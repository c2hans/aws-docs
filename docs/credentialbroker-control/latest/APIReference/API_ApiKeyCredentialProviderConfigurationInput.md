---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_ApiKeyCredentialProviderConfigurationInput.html
---

# ApiKeyCredentialProviderConfigurationInput

API key credential provider input configuration. On create, apiKeySecretInput is required (enforced by the service); on update it is optional and omitting it leaves the stored secret unchanged.

## Contents
<a name="API_ApiKeyCredentialProviderConfigurationInput_Contents"></a>

 ** apiKeySecretInput **   <a name="credentialbrokercontrol-Type-ApiKeyCredentialProviderConfigurationInput-apiKeySecretInput"></a>
API key material: a raw managed key or an external secret reference.
Type: [ApiKeySecretInput](API_ApiKeySecretInput.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_ApiKeyCredentialProviderConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/ApiKeyCredentialProviderConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/ApiKeyCredentialProviderConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/ApiKeyCredentialProviderConfigurationInput)
