---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_OidcConfigOutput.html
---

# OidcConfigOutput

The OpenID Connect (OIDC) settings for an identity provider.

## Contents
<a name="API_OidcConfigOutput_Contents"></a>

 ** AuthorizationEndpoint **   <a name="amplifygen3-Type-OidcConfigOutput-AuthorizationEndpoint"></a>
The authorization endpoint of the OpenID Connect (OIDC) provider.
Type: String
Required: No

 ** AuthorizeRequestParams **   <a name="amplifygen3-Type-OidcConfigOutput-AuthorizeRequestParams"></a>
Additional parameters to include in the authorization request.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 20 items.
Required: No

 ** ClientId **   <a name="amplifygen3-Type-OidcConfigOutput-ClientId"></a>
The client ID for the identity provider.
Type: String
Required: No

 ** GrantType **   <a name="amplifygen3-Type-OidcConfigOutput-GrantType"></a>
The OAuth grant type used to obtain tokens.
Type: String
Valid Values: `CODE | CODE_WITH_PKCE`
Required: No

 ** IssuerUrl **   <a name="amplifygen3-Type-OidcConfigOutput-IssuerUrl"></a>
The issuer URL for the OpenID Connect (OIDC) provider.
Type: String
Required: No

 ** RefreshTokenStrategy **   <a name="amplifygen3-Type-OidcConfigOutput-RefreshTokenStrategy"></a>
The strategy used to obtain refresh tokens.
Type: String
Valid Values: `OFFLINE_ACCESS_SCOPE | NO_SCOPE`
Required: No

 ** TokenEndpoint **   <a name="amplifygen3-Type-OidcConfigOutput-TokenEndpoint"></a>
The token endpoint of the OpenID Connect (OIDC) provider.
Type: String
Required: No

 ** TokenRequestParams **   <a name="amplifygen3-Type-OidcConfigOutput-TokenRequestParams"></a>
Additional parameters to include in the token request.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 20 items.
Required: No

 ** TokenType **   <a name="amplifygen3-Type-OidcConfigOutput-TokenType"></a>
The type of token used to authorize requests.
Type: String
Valid Values: `ID | ACCESS`
Required: No

 ** TokenValidations **   <a name="amplifygen3-Type-OidcConfigOutput-TokenValidations"></a>
The validations applied to tokens.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

## See Also
<a name="API_OidcConfigOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/OidcConfigOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/OidcConfigOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/OidcConfigOutput)
