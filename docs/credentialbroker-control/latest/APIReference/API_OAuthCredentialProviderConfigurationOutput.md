---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_OAuthCredentialProviderConfigurationOutput.html
---

# OAuthCredentialProviderConfigurationOutput

Resolved OAuth configuration with redacted client authentication details.

## Contents
<a name="API_OAuthCredentialProviderConfigurationOutput_Contents"></a>

 ** allowedGrantTypes **   <a name="credentialbrokercontrol-Type-OAuthCredentialProviderConfigurationOutput-allowedGrantTypes"></a>
The grant types this credential provider is allowed to use. A token request naming a grant that is not in this list is rejected.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 4 items.
Valid Values: `CLIENT_CREDENTIALS | TOKEN_EXCHANGE | JWT_AUTHORIZATION_GRANT | AUTHORIZATION_CODE`
Required: Yes

 ** allowedSessionBindingUrls **   <a name="credentialbrokercontrol-Type-OAuthCredentialProviderConfigurationOutput-allowedSessionBindingUrls"></a>
The return URLs this provider accepts at the end of a user consent flow, as configured at creation. Present only when the provider allows the AUTHORIZATION\_CODE grant.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https?://(\[[0-9A-Fa-f:]+\]|[^\s:/?#\[\]]+)(:[0-9]+)?(/[^\s]*)?`
Required: No

 ** callbackUrls **   <a name="credentialbrokercontrol-Type-OAuthCredentialProviderConfigurationOutput-callbackUrls"></a>
Redirect URIs to register with the authorization server as allowed callbacks for this provider. These are the URLs the authorization server redirects a user to after they complete the authorization flow. Present only when the provider allows the AUTHORIZATION\_CODE grant.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://[^\s]+`
Required: No

 ** encryptionConfiguration **   <a name="credentialbrokercontrol-Type-OAuthCredentialProviderConfigurationOutput-encryptionConfiguration"></a>
How cached tokens are encrypted at rest. Set exactly one member: a customer-managed configuration must name a KMS key, and a service-managed configuration takes no parameters.
Type: [EncryptionConfiguration](API_EncryptionConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** encryptionSource **   <a name="credentialbrokercontrol-Type-OAuthCredentialProviderConfigurationOutput-encryptionSource"></a>
Whether encryptionConfiguration comes from the pool or the provider override.
Type: String
Valid Values: `INHERITED | PROVIDER_OVERRIDE`
Required: No

 ** idcInstanceArn **   <a name="credentialbrokercontrol-Type-OAuthCredentialProviderConfigurationOutput-idcInstanceArn"></a>
Amazon Resource Name of the IAM Identity Center instance to associate with a pool. The instance must already exist and be in the same Region as the pool.
Type: String
Pattern: `arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):sso:::instance/ssoins-[0-9a-f]{16}`
Required: No

 ** identityCenterApplicationArn **   <a name="credentialbrokercontrol-Type-OAuthCredentialProviderConfigurationOutput-identityCenterApplicationArn"></a>
Amazon Resource Name of the IAM Identity Center application created for a pool. Service-generated and read-only. It is created when an Identity Center instance is associated with the pool and deleted when the association is removed. Because the application belongs to the pool, every credential provider in that pool reports the same value.
Type: String
Pattern: `arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):sso::[0-9]{12}:application/ssoins-[0-9a-f]{16}/apl-[0-9a-f]{16}`
Required: No

 ** vendorConfigurationOutput **   <a name="credentialbrokercontrol-Type-OAuthCredentialProviderConfigurationOutput-vendorConfigurationOutput"></a>
Resolved discovery and redacted client authentication details.
Type: [OAuthVendorConfigurationOutput](API_OAuthVendorConfigurationOutput.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_OAuthCredentialProviderConfigurationOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/OAuthCredentialProviderConfigurationOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/OAuthCredentialProviderConfigurationOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/OAuthCredentialProviderConfigurationOutput)
