---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceTargetConfiguration.html
---

# ResourceTargetConfiguration

The backup configuration for a resource target, according to its type.

## Contents
<a name="API_BKE_ResourceTargetConfiguration_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** MssqlDatabase **   <a name="Backup-Type-BKE_ResourceTargetConfiguration-MssqlDatabase"></a>
The backup configuration for a Microsoft SQL Server database.
Type: [ResourceTargetConfigurationForMssqlDatabase](API_BKE_ResourceTargetConfigurationForMssqlDatabase.md) object
Required: No

 ** NasFilesystem **   <a name="Backup-Type-BKE_ResourceTargetConfiguration-NasFilesystem"></a>
The backup configuration for a network-attached storage (NAS) filesystem.
Type: [ResourceTargetConfigurationForNasFilesystem](API_BKE_ResourceTargetConfigurationForNasFilesystem.md) object
Required: No

 ** OracledbDatabase **   <a name="Backup-Type-BKE_ResourceTargetConfiguration-OracledbDatabase"></a>
The backup configuration for an Oracle database.
Type: [ResourceTargetConfigurationForOracledbDatabase](API_BKE_ResourceTargetConfigurationForOracledbDatabase.md) object
Required: No

 ** ServerFilesystem **   <a name="Backup-Type-BKE_ResourceTargetConfiguration-ServerFilesystem"></a>
The backup configuration for a server filesystem.
Type: [ResourceTargetConfigurationForServerFilesystem](API_BKE_ResourceTargetConfigurationForServerFilesystem.md) object
Required: No

 ** VmwareVm **   <a name="Backup-Type-BKE_ResourceTargetConfiguration-VmwareVm"></a>
The backup configuration for a VMware virtual machine.
Type: [ResourceTargetConfigurationForVmwareVm](API_BKE_ResourceTargetConfigurationForVmwareVm.md) object
Required: No

## See Also
<a name="API_BKE_ResourceTargetConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceTargetConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceTargetConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceTargetConfiguration)
