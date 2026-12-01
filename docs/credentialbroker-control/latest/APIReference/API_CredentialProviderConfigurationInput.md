---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_CredentialProviderConfigurationInput.html
---

# CredentialProviderConfigurationInput

Credential provider input configuration. Exactly one member is set based on the provider type. The same shape is used for create and update: on create the service requires the type-specific fields (enforced in the business layer); on update every field is optional and an omitted field is left unchanged (partial update).

## Contents
<a name="API_CredentialProviderConfigurationInput_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** apiKeyConfiguration **   <a name="credentialbrokercontrol-Type-CredentialProviderConfigurationInput-apiKeyConfiguration"></a>
API key configuration.
Type: [ApiKeyCredentialProviderConfigurationInput](API_ApiKeyCredentialProviderConfigurationInput.md) object
Required: No

 ** oauthConfiguration **   <a name="credentialbrokercontrol-Type-CredentialProviderConfigurationInput-oauthConfiguration"></a>
OAuth / OIDC configuration.
Type: [OAuthCredentialProviderConfigurationInput](API_OAuthCredentialProviderConfigurationInput.md) object
Required: No

## See Also
<a name="API_CredentialProviderConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/CredentialProviderConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/CredentialProviderConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/CredentialProviderConfigurationInput)
