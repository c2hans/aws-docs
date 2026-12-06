---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryCertificate.html
---

# InventoryCertificate

One certificate observed in the organization's accounts. This is a record of what was observed, not an AWS resource.

## Contents
<a name="API_InventoryCertificate_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Identifier **   <a name="ACM-Type-InventoryCertificate-Identifier"></a>
The certificate's identifier in the inventory.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: Yes

 ** Identity **   <a name="ACM-Type-InventoryCertificate-Identity"></a>
Who or what the certificate identifies.
Type: [InventoryCertificateIdentity](API_InventoryCertificateIdentity.md) object
Required: Yes

 ** MaterialType **   <a name="ACM-Type-InventoryCertificate-MaterialType"></a>
The kind of certificate.
Type: String
Valid Values: `X509_CERTIFICATE`
Required: Yes

 ** UsageCount **   <a name="ACM-Type-InventoryCertificate-UsageCount"></a>
The number of places the certificate was observed in use, counted when it was last collected. It can lag the `TotalCount` of [ListInventoryUsages](API_ListInventoryUsages.md).
Type: Long
Required: Yes

 ** Validity **   <a name="ACM-Type-InventoryCertificate-Validity"></a>
When the certificate is valid.
Type: [ValidityWindow](API_ValidityWindow.md) object
Required: Yes

 ** FindingCounts **   <a name="ACM-Type-InventoryCertificate-FindingCounts"></a>
Counts of open findings by severity. Absent until findings have been evaluated for this certificate.
Type: [FindingCounts](API_FindingCounts.md) object
Required: No

 ** HighestFindingSeverity **   <a name="ACM-Type-InventoryCertificate-HighestFindingSeverity"></a>
The certificate's health: the highest severity among its open findings, or `HEALTHY`, `NOT_APPLICABLE`, or `NOT_EVALUATED`.
Type: String
Valid Values: `CRITICAL | HIGH | MEDIUM | LOW | INFORMATIONAL | HEALTHY | NOT_APPLICABLE | NOT_EVALUATED`
Required: No

 ** RelatedResourceCount **   <a name="ACM-Type-InventoryCertificate-RelatedResourceCount"></a>
The number of related resources that [ListInventoryRelatedResources](API_ListInventoryRelatedResources.md) lists for the certificate. It is counted each time the inventory updates the certificate, so it can lag that operation's `TotalCount`. Absent when it has not been counted.
Type: Long
Valid Range: Minimum value of 0.
Required: No

 ** X509Details **   <a name="ACM-Type-InventoryCertificate-X509Details"></a>
Details of an X.509 certificate. Present when `MaterialType` is `X509_CERTIFICATE`.
Type: [InventoryX509Details](API_InventoryX509Details.md) object
Required: No

## See Also
<a name="API_InventoryCertificate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryCertificate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryCertificate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryCertificate)
