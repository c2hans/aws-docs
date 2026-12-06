---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryCertificateIdentity.html
---

# InventoryCertificateIdentity

Who or what a certificate identifies.

## Contents
<a name="API_InventoryCertificateIdentity_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Identifiers **   <a name="ACM-Type-InventoryCertificateIdentity-Identifiers"></a>
The names the certificate identifies, such as its DNS subject alternative names, up to the first 100. `HasAdditionalIdentifiers` says whether there are more.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: Yes

 ** HasAdditionalIdentifiers **   <a name="ACM-Type-InventoryCertificateIdentity-HasAdditionalIdentifiers"></a>
Specifies whether the certificate has more identifiers than are returned in `Identifiers`. If `true`, only the first 100 are returned.
Type: Boolean
Required: No

 ** Subject **   <a name="ACM-Type-InventoryCertificateIdentity-Subject"></a>
The subject distinguished name. Absent for a certificate without a subject.
Type: String
Required: No

## See Also
<a name="API_InventoryCertificateIdentity_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryCertificateIdentity)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryCertificateIdentity)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryCertificateIdentity)
