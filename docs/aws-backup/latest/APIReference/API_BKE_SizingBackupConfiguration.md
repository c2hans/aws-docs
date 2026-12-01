---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_SizingBackupConfiguration.html
---

# SizingBackupConfiguration

The backup configuration for a workload used to calculate appliance sizing recommendations.

## Contents
<a name="API_BKE_SizingBackupConfiguration_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** MssqlDatabase **   <a name="Backup-Type-BKE_SizingBackupConfiguration-MssqlDatabase"></a>
The backup configuration for a Microsoft SQL Server database workload.
Type: [SizingDatabaseBackupConfiguration](API_BKE_SizingDatabaseBackupConfiguration.md) object
Required: No

 ** Nas **   <a name="Backup-Type-BKE_SizingBackupConfiguration-Nas"></a>
The backup configuration for a network-attached storage (NAS) workload.
Type: [SizingNasBackupConfiguration](API_BKE_SizingNasBackupConfiguration.md) object
Required: No

 ** OracleDatabase **   <a name="Backup-Type-BKE_SizingBackupConfiguration-OracleDatabase"></a>
The backup configuration for an Oracle database workload.
Type: [SizingDatabaseBackupConfiguration](API_BKE_SizingDatabaseBackupConfiguration.md) object
Required: No

 ** PhysicalServer **   <a name="Backup-Type-BKE_SizingBackupConfiguration-PhysicalServer"></a>
The backup configuration for a physical server workload.
Type: [SizingStandardBackupConfiguration](API_BKE_SizingStandardBackupConfiguration.md) object
Required: No

 ** VmwareVm **   <a name="Backup-Type-BKE_SizingBackupConfiguration-VmwareVm"></a>
The backup configuration for a VMware virtual machine workload.
Type: [SizingStandardBackupConfiguration](API_BKE_SizingStandardBackupConfiguration.md) object
Required: No

## See Also
<a name="API_BKE_SizingBackupConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/SizingBackupConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/SizingBackupConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/SizingBackupConfiguration)
