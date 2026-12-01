---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSigners.html
---

# WorkloadIdentityOutboundSigners

Contains a workload identity provider's outbound signing material. An outbound signer is the signing authority a provider uses to issue credentials of one format.

This data type is used as a response element in the [CreateWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityProvider.html) and [GetWorkloadIdentityProvider](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetWorkloadIdentityProvider.html) operations. None of the outbound signer operations returns it.

The two format members are named `X509` and `Jwt`, after the credential the signers under them issue, and they are spelled the way the `SignerType` enumeration spells them. A format with no signer reports an empty list, a format in the middle of a rotation reports both entries, and retired entries are omitted. There is one `OidcIssuerUri` and one `BundleEndpointUrl` per provider, covering every signer reported here.

## Contents
<a name="API_WorkloadIdentityOutboundSigners_Contents"></a>

 ** BundleEndpointUrl **
The SPIFFE trust bundle endpoint for the provider's trust domain.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: No

 ** Jwt.member.N **
The provider's JSON Web Token (JWT) outbound signers, one for each supported signing algorithm, created with the provider.
Type: Array of [WorkloadIdentityJwtOutboundSignerDetail](API_WorkloadIdentityJwtOutboundSignerDetail.md) objects
Array Members: Maximum number of 10 items.
Required: No

 ** OidcIssuerUri **
The issuer URI of the provider. It matches the `iss` claim of the JWT SPIFFE Verifiable Identity Document (SVID) credentials that the provider issues, and it is the OpenID Connect (OIDC) discovery root for the provider's JSON Web Key Set (JWKS).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: No

 ** X509.member.N **
The provider's X.509 outbound signers. The list is empty until a certificate authority is attached.
Type: Array of [WorkloadIdentityX509OutboundSignerDetail](API_WorkloadIdentityX509OutboundSignerDetail.md) objects
Array Members: Maximum number of 10 items.
Required: No

## See Also
<a name="API_WorkloadIdentityOutboundSigners_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityOutboundSigners)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityOutboundSigners)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityOutboundSigners)
