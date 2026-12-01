---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_CredentialProviderConfigurationOutput.html
---

# CredentialProviderConfigurationOutput

Type-specific output configuration. The member that is set matches the provider type.

## Contents
<a name="API_CredentialProviderConfigurationOutput_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** apiKeyConfiguration **   <a name="credentialbrokercontrol-Type-CredentialProviderConfigurationOutput-apiKeyConfiguration"></a>
Configuration of an API key credential provider, with the key reported as a Secrets Manager ARN rather than a value.
Type: [ApiKeyCredentialProviderConfigurationOutput](API_ApiKeyCredentialProviderConfigurationOutput.md) object
Required: No

 ** oauthConfiguration **   <a name="credentialbrokercontrol-Type-CredentialProviderConfigurationOutput-oauthConfiguration"></a>
Configuration of an OAuth credential provider.
Type: [OAuthCredentialProviderConfigurationOutput](API_OAuthCredentialProviderConfigurationOutput.md) object
Required: No

## See Also
<a name="API_CredentialProviderConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/CredentialProviderConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/CredentialProviderConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/CredentialProviderConfigurationOutput)
