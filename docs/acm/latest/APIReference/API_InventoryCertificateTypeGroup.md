---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryCertificateTypeGroup.html
---

# InventoryCertificateTypeGroup

The `HIGHEST_FINDING_SEVERITY` groups of one certificate type. Empty groups are omitted, and the rest are ordered by `Count`, descending. The groups sum to `CertificateCount`.

## Contents
<a name="API_InventoryCertificateTypeGroup_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** CertificateCount **   <a name="ACM-Type-InventoryCertificateTypeGroup-CertificateCount"></a>
The number of certificates of this type in the organization's inventory, evaluated or not. It comes from the same precomputed counts as `GetInventoryInsightsOutput.CertificateCount`.
Type: Long
Required: Yes

 ** CertificateType **   <a name="ACM-Type-InventoryCertificateTypeGroup-CertificateType"></a>
The certificate type these groups count.
Type: String
Valid Values: `PUBLIC_TLS | PRIVATE_TLS | ACME | IMPORTED | OTHER`
Required: Yes

 ** Groups **   <a name="ACM-Type-InventoryCertificateTypeGroup-Groups"></a>
The severity groups of this certificate type, with the `CertificateHealthSeverity` value as each group's `Value`.
Type: Array of [InventoryAggregateGroup](API_InventoryAggregateGroup.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: Yes

## See Also
<a name="API_InventoryCertificateTypeGroup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryCertificateTypeGroup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryCertificateTypeGroup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryCertificateTypeGroup)
