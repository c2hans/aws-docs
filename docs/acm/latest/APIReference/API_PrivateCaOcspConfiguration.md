---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_PrivateCaOcspConfiguration.html
---

# PrivateCaOcspConfiguration

A certificate authority's Online Certificate Status Protocol (OCSP) configuration. For details, see `OcspConfiguration` in the AWS Private CA API Reference.

## Contents
<a name="API_PrivateCaOcspConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Enabled **   <a name="ACM-Type-PrivateCaOcspConfiguration-Enabled"></a>
Specifies whether the certificate authority answers OCSP requests.
Type: Boolean
Required: Yes

 ** OcspCustomCname **   <a name="ACM-Type-PrivateCaOcspConfiguration-OcspCustomCname"></a>
A DNS name that certificates name as the OCSP responder in place of the AWS Private CA endpoint.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 253.
Pattern: `[-a-zA-Z0-9;/?:@&=+$,%_.!~*()']*`
Required: No

## See Also
<a name="API_PrivateCaOcspConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/PrivateCaOcspConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/PrivateCaOcspConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/PrivateCaOcspConfiguration)
