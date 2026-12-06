---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_PrivateCaRevocationConfiguration.html
---

# PrivateCaRevocationConfiguration

A certificate authority's revocation configuration. For details, see `RevocationConfiguration` in the AWS Private CA API Reference.

## Contents
<a name="API_PrivateCaRevocationConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** CrlConfiguration **   <a name="ACM-Type-PrivateCaRevocationConfiguration-CrlConfiguration"></a>
The certificate authority's certificate revocation list (CRL) configuration, if it has one.
Type: [PrivateCaCrlConfiguration](API_PrivateCaCrlConfiguration.md) object
Required: No

 ** OcspConfiguration **   <a name="ACM-Type-PrivateCaRevocationConfiguration-OcspConfiguration"></a>
The Online Certificate Status Protocol (OCSP) support the certificate authority provides, if any.
Type: [PrivateCaOcspConfiguration](API_PrivateCaOcspConfiguration.md) object
Required: No

## See Also
<a name="API_PrivateCaRevocationConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/PrivateCaRevocationConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/PrivateCaRevocationConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/PrivateCaRevocationConfiguration)
