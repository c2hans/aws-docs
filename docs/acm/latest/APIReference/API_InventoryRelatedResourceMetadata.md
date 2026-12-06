---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryRelatedResourceMetadata.html
---

# InventoryRelatedResourceMetadata

Metadata for a related resource. Exactly one member is set: `AcmCertificate` for `ACM_CERTIFICATE`, or `PcaCertificateAuthority` for `PCA_CERTIFICATE_AUTHORITY`.

## Contents
<a name="API_InventoryRelatedResourceMetadata_Contents"></a>

**Note**
In the following list, the required parameters are described first.

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** AcmCertificate **   <a name="ACM-Type-InventoryRelatedResourceMetadata-AcmCertificate"></a>
Metadata of an `ACM_CERTIFICATE`, from ACM [DescribeCertificate](API_DescribeCertificate.md).
Type: [AcmMetadataCertificate](API_AcmMetadataCertificate.md) object
Required: No

 ** PcaCertificateAuthority **   <a name="ACM-Type-InventoryRelatedResourceMetadata-PcaCertificateAuthority"></a>
Metadata of a `PCA_CERTIFICATE_AUTHORITY`, from AWS Private Certificate Authority (AWS Private CA) DescribeCertificateAuthority.
Type: [PrivateCaMetadataCertificateAuthority](API_PrivateCaMetadataCertificateAuthority.md) object
Required: No

## See Also
<a name="API_InventoryRelatedResourceMetadata_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryRelatedResourceMetadata)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryRelatedResourceMetadata)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryRelatedResourceMetadata)
