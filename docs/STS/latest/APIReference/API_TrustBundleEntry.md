---
source_url: https://docs.aws.amazon.com/STS/latest/APIReference/API_TrustBundleEntry.html
---

# TrustBundleEntry

A SPIFFE trust bundle and the trust domain that it belongs to.

## Contents
<a name="API_TrustBundleEntry_Contents"></a>

 ** Bundle **
The SPIFFE trust bundle for the trust domain, as a JSON document. The document is a JSON Web Key (JWK) Set, as defined in [RFC 7517](https://tools.ietf.org/html/rfc7517), with the following members:
+  `spiffe_refresh_hint` – How often, in seconds, to get the trust bundle again.
+  `keys` – The public keys for the trust domain. A key with a `use` value of `x509-svid` verifies X509-SVIDs, and its `x5c` member contains the root certificate authority (CA) certificate. A key with a `use` value of `jwt-svid` verifies JWT-SVIDs, and its `kid` member matches the `kid` header of the JWT-SVIDs that it signs.
For more information, see [SPIFFE Trust Domain and Bundle](https://github.com/spiffe/spiffe/blob/main/standards/SPIFFE_Trust_Domain_and_Bundle.md).
Type: String
Required: Yes

 ** TrustDomain **
The SPIFFE trust domain that the trust bundle is for, for example `example.org`. The SPIFFE IDs of workloads in this trust domain begin with `spiffe://` followed by the trust domain.
Type: String
Required: Yes

## See Also
<a name="API_TrustBundleEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/sts-2011-06-15/TrustBundleEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/sts-2011-06-15/TrustBundleEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/sts-2011-06-15/TrustBundleEntry)
