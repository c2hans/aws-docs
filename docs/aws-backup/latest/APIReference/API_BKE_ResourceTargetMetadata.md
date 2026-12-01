---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceTargetMetadata.html
---

# ResourceTargetMetadata

Contains metadata about a resource target, according to its type.

## Contents
<a name="API_BKE_ResourceTargetMetadata_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** MssqlDatabase **   <a name="Backup-Type-BKE_ResourceTargetMetadata-MssqlDatabase"></a>
The metadata for a Microsoft SQL Server database.
Type: [ResourceTargetMetadataForMssqlDatabase](API_BKE_ResourceTargetMetadataForMssqlDatabase.md) object
Required: No

 ** NasFilesystem **   <a name="Backup-Type-BKE_ResourceTargetMetadata-NasFilesystem"></a>
The metadata for a network-attached storage (NAS) filesystem.
Type: [ResourceTargetMetadataForNasFilesystem](API_BKE_ResourceTargetMetadataForNasFilesystem.md) object
Required: No

 ** OracledbDatabase **   <a name="Backup-Type-BKE_ResourceTargetMetadata-OracledbDatabase"></a>
The metadata for an Oracle database.
Type: [ResourceTargetMetadataForOracledbDatabase](API_BKE_ResourceTargetMetadataForOracledbDatabase.md) object
Required: No

 ** ServerFilesystem **   <a name="Backup-Type-BKE_ResourceTargetMetadata-ServerFilesystem"></a>
The metadata for a server filesystem.
Type: [ResourceTargetMetadataForServerFilesystem](API_BKE_ResourceTargetMetadataForServerFilesystem.md) object
Required: No

 ** VmwareVm **   <a name="Backup-Type-BKE_ResourceTargetMetadata-VmwareVm"></a>
The metadata for a VMware virtual machine.
Type: [ResourceTargetMetadataForVmwareVm](API_BKE_ResourceTargetMetadataForVmwareVm.md) object
Required: No

## See Also
<a name="API_BKE_ResourceTargetMetadata_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceTargetMetadata)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceTargetMetadata)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceTargetMetadata)
