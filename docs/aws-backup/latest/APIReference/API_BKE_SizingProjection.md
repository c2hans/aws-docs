---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_SizingProjection.html
---

# SizingProjection

Contains the recommended node count and storage capacity for one year of a sizing projection.

## Contents
<a name="API_BKE_SizingProjection_Contents"></a>

 ** DataStorageSizeTiBPerNode **   <a name="Backup-Type-BKE_SizingProjection-DataStorageSizeTiBPerNode"></a>
The recommended data storage capacity per node, in tebibytes (TiB).
Type: Double
Required: Yes

 ** MetadataStorageSizeTiBPerNode **   <a name="Backup-Type-BKE_SizingProjection-MetadataStorageSizeTiBPerNode"></a>
The recommended metadata storage capacity per node, in tebibytes (TiB).
Type: Double
Required: Yes

 ** RequiredNodeCount **   <a name="Backup-Type-BKE_SizingProjection-RequiredNodeCount"></a>
The recommended number of appliance nodes for the projection year.
Type: Long
Required: Yes

 ** Year **   <a name="Backup-Type-BKE_SizingProjection-Year"></a>
The year of the projection period that this projection describes, numbered from 1 to the value of `ProjectionYears`.
Type: Integer
Required: Yes

## See Also
<a name="API_BKE_SizingProjection_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/SizingProjection)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/SizingProjection)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/SizingProjection)
