---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryRelatedResource.html
---

# InventoryRelatedResource

An AWS Certificate Manager or AWS Private Certificate Authority (AWS Private CA) resource that a certificate maps to.

## Contents
<a name="API_InventoryRelatedResource_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** ResourceArn **   <a name="ACM-Type-InventoryRelatedResource-ResourceArn"></a>
The resource's ARN.
Type: String
Length Constraints: Minimum length of 11. Maximum length of 2048.
Pattern: `arn:[a-z0-9-]+:[a-z0-9-]+:[^:]*:[^:]*:.+`
Required: Yes

 ** ResourceType **   <a name="ACM-Type-InventoryRelatedResource-ResourceType"></a>
The type of the resource.
Type: String
Valid Values: `ACM_CERTIFICATE | PCA_CERTIFICATE | PCA_CERTIFICATE_AUTHORITY`
Required: Yes

 ** AssociationStatus **   <a name="ACM-Type-InventoryRelatedResource-AssociationStatus"></a>
Specifies whether the ACM certificate still holds this certificate. Present only for `ACM_CERTIFICATE`.
Type: String
Valid Values: `CURRENT | REPLACED`
Required: No

 ** IssuanceType **   <a name="ACM-Type-InventoryRelatedResource-IssuanceType"></a>
How AWS Certificate Manager holds the certificate. Present only for `ACM_CERTIFICATE`.
Type: String
Valid Values: `AMAZON_ISSUED | PRIVATE_CA_ISSUED | IMPORTED | EXTERNAL | PRIVATE_CA_DIRECT`
Required: No

 ** Metadata **   <a name="ACM-Type-InventoryRelatedResource-Metadata"></a>
What ACM or AWS Private CA reported for the resource named by `ResourceArn` when the inventory last read it. It describes that resource, not necessarily this certificate. Absent when the inventory holds no read of the resource, and always absent for `PCA_CERTIFICATE`.
Type: [InventoryRelatedResourceMetadata](API_InventoryRelatedResourceMetadata.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_InventoryRelatedResource_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryRelatedResource)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryRelatedResource)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryRelatedResource)
