---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_AuthorizationServerMetadata.html
---

# AuthorizationServerMetadata

An authorization server's OAuth endpoints, stated explicitly rather than discovered. Use this when the authorization server publishes no discovery document, or when you want to pin the endpoints instead of resolving them.

## Contents
<a name="API_AuthorizationServerMetadata_Contents"></a>

 ** issuer **   <a name="credentialbrokercontrol-Type-AuthorizationServerMetadata-issuer"></a>
Identifier the authorization server uses for itself, as it appears in the tokens it issues.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://[^\s]+`
Required: Yes

 ** tokenEndpoint **   <a name="credentialbrokercontrol-Type-AuthorizationServerMetadata-tokenEndpoint"></a>
An HTTPS URL identifying or exposed by an authorization server, its issuer identifier, its authorization endpoint, or its token endpoint.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://[^\s]+`
Required: Yes

 ** authorizationEndpoint **   <a name="credentialbrokercontrol-Type-AuthorizationServerMetadata-authorizationEndpoint"></a>
Where the end user is sent to grant consent. Required in practice for a provider using AUTHORIZATION\_CODE, which has no other source for it; a provider that resolves its endpoints from discoveryUrl instead takes it from the discovery document. Optional so the grants that never redirect a browser need not supply one.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://[^\s]+`
Required: No

## See Also
<a name="API_AuthorizationServerMetadata_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/AuthorizationServerMetadata)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/AuthorizationServerMetadata)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/AuthorizationServerMetadata)
