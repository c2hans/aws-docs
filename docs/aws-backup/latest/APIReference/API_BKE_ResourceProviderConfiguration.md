---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceProviderConfiguration.html
---

# ResourceProviderConfiguration

The configuration for a resource provider, according to its type.

## Contents
<a name="API_BKE_ResourceProviderConfiguration_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** MssqlServer **   <a name="Backup-Type-BKE_ResourceProviderConfiguration-MssqlServer"></a>
The configuration for a Microsoft SQL Server.
Type: [ResourceProviderConfigurationForMssqlServer](API_BKE_ResourceProviderConfigurationForMssqlServer.md) object
Required: No

 ** NasShare **   <a name="Backup-Type-BKE_ResourceProviderConfiguration-NasShare"></a>
The configuration for a network-attached storage (NAS) share.
Type: [ResourceProviderConfigurationForNasShare](API_BKE_ResourceProviderConfigurationForNasShare.md) object
Required: No

 ** OracledbCluster **   <a name="Backup-Type-BKE_ResourceProviderConfiguration-OracledbCluster"></a>
The configuration for an Oracle database cluster.
Type: [ResourceProviderConfigurationForOracledbCluster](API_BKE_ResourceProviderConfigurationForOracledbCluster.md) object
Required: No

 ** OracledbServer **   <a name="Backup-Type-BKE_ResourceProviderConfiguration-OracledbServer"></a>
The configuration for an Oracle database server.
Type: [ResourceProviderConfigurationForOracledbServer](API_BKE_ResourceProviderConfigurationForOracledbServer.md) object
Required: No

 ** ServerHost **   <a name="Backup-Type-BKE_ResourceProviderConfiguration-ServerHost"></a>
The configuration for a server host.
Type: [ResourceProviderConfigurationForServerHost](API_BKE_ResourceProviderConfigurationForServerHost.md) object
Required: No

 ** VmwareEsxi **   <a name="Backup-Type-BKE_ResourceProviderConfiguration-VmwareEsxi"></a>
The configuration for a VMware ESXi host.
Type: [ResourceProviderConfigurationForVmwareEsxi](API_BKE_ResourceProviderConfigurationForVmwareEsxi.md) object
Required: No

 ** VmwareVcenter **   <a name="Backup-Type-BKE_ResourceProviderConfiguration-VmwareVcenter"></a>
The configuration for a VMware vCenter Server.
Type: [ResourceProviderConfigurationForVmwareVcenter](API_BKE_ResourceProviderConfigurationForVmwareVcenter.md) object
Required: No

## See Also
<a name="API_BKE_ResourceProviderConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceProviderConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceProviderConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceProviderConfiguration)
