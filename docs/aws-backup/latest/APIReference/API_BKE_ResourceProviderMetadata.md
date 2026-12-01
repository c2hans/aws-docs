---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceProviderMetadata.html
---

# ResourceProviderMetadata

Contains metadata about a resource provider, according to its type.

## Contents
<a name="API_BKE_ResourceProviderMetadata_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** MssqlServer **   <a name="Backup-Type-BKE_ResourceProviderMetadata-MssqlServer"></a>
The metadata for a Microsoft SQL Server.
Type: [ResourceProviderMetadataForMssqlServer](API_BKE_ResourceProviderMetadataForMssqlServer.md) object
Required: No

 ** NasShare **   <a name="Backup-Type-BKE_ResourceProviderMetadata-NasShare"></a>
The metadata for a network-attached storage (NAS) share.
Type: [ResourceProviderMetadataForNasShare](API_BKE_ResourceProviderMetadataForNasShare.md) object
Required: No

 ** OracledbCluster **   <a name="Backup-Type-BKE_ResourceProviderMetadata-OracledbCluster"></a>
The metadata for an Oracle database cluster.
Type: [ResourceProviderMetadataForOracledbCluster](API_BKE_ResourceProviderMetadataForOracledbCluster.md) object
Required: No

 ** OracledbServer **   <a name="Backup-Type-BKE_ResourceProviderMetadata-OracledbServer"></a>
The metadata for an Oracle database server.
Type: [ResourceProviderMetadataForOracledbServer](API_BKE_ResourceProviderMetadataForOracledbServer.md) object
Required: No

 ** ServerHost **   <a name="Backup-Type-BKE_ResourceProviderMetadata-ServerHost"></a>
The metadata for a server host.
Type: [ResourceProviderMetadataForServerHost](API_BKE_ResourceProviderMetadataForServerHost.md) object
Required: No

 ** VmwareEsxi **   <a name="Backup-Type-BKE_ResourceProviderMetadata-VmwareEsxi"></a>
The metadata for a VMware ESXi host.
Type: [ResourceProviderMetadataForVmwareEsxi](API_BKE_ResourceProviderMetadataForVmwareEsxi.md) object
Required: No

 ** VmwareVcenter **   <a name="Backup-Type-BKE_ResourceProviderMetadata-VmwareVcenter"></a>
The metadata for a VMware vCenter Server.
Type: [ResourceProviderMetadataForVmwareVcenter](API_BKE_ResourceProviderMetadataForVmwareVcenter.md) object
Required: No

## See Also
<a name="API_BKE_ResourceProviderMetadata_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceProviderMetadata)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceProviderMetadata)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceProviderMetadata)
