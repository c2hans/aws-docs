---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_AcmCertificateOptions.html
---

# AcmCertificateOptions

The certificate options a member operation can set: `Export` and `ValidationMethod`. For details, see [CertificateOptions](API_CertificateOptions.md).

## Contents
<a name="API_AcmCertificateOptions_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Export **   <a name="ACM-Type-AcmCertificateOptions-Export"></a>
Specifies whether the certificate can be exported. ACM decides whether this value can change. For details, see [CertificateOptions](API_CertificateOptions.md).
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

 ** ValidationMethod **   <a name="ACM-Type-AcmCertificateOptions-ValidationMethod"></a>
How ACM validates that the certificate's owner controls its domains.
Type: String
Valid Values: `EMAIL | DNS | HTTP`
Required: No

## See Also
<a name="API_AcmCertificateOptions_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/AcmCertificateOptions)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/AcmCertificateOptions)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/AcmCertificateOptions)
