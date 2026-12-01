---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_IdentityProviderConfigRequest.html
---

# IdentityProviderConfigRequest

The identity provider configuration to apply to an Amplify Gen 3 app.

## Contents
<a name="API_IdentityProviderConfigRequest_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** IamIdentityCenter **   <a name="amplifygen3-Type-IdentityProviderConfigRequest-IamIdentityCenter"></a>
The IAM Identity Center settings.
Type: [IamIdentityCenterConfig](API_IamIdentityCenterConfig.md) object
Required: No

 ** Oidc **   <a name="amplifygen3-Type-IdentityProviderConfigRequest-Oidc"></a>
The OpenID Connect (OIDC) settings.
Type: [OidcConfig](API_OidcConfig.md) object
Required: No

## See Also
<a name="API_IdentityProviderConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/IdentityProviderConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/IdentityProviderConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/IdentityProviderConfigRequest)
