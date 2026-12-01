---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceTargetMetadataForMssqlDatabase.html
---

# ResourceTargetMetadataForMssqlDatabase

Contains metadata about a Microsoft SQL Server database.

## Contents
<a name="API_BKE_ResourceTargetMetadataForMssqlDatabase_Contents"></a>

 ** CompatibilityLevel **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-CompatibilityLevel"></a>
The compatibility level of the Microsoft SQL Server database.
Type: String
Required: No

 ** DatabaseIdentifier **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-DatabaseIdentifier"></a>
The identifier of the database.
Type: String
Required: No

 ** DatabaseName **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-DatabaseName"></a>
The name of the database.
Type: String
Required: No

 ** FilestreamStatus **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-FilestreamStatus"></a>
The FILESTREAM status of the Microsoft SQL Server database.
Type: String
Required: No

 ** InstanceName **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-InstanceName"></a>
The name of the Microsoft SQL Server instance that contains the database.
Type: String
Required: No

 ** IsSystemDb **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-IsSystemDb"></a>
Specifies whether the database is a system database.
Type: Boolean
Required: No

 ** LogicalSizeInBytes **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-LogicalSizeInBytes"></a>
The logical size of the database, in bytes.
Type: Long
Required: No

 ** RecoveryModel **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-RecoveryModel"></a>
The recovery model of the Microsoft SQL Server database.
Type: String
Valid Values: `SIMPLE | FULL | BULK_LOGGED`
Required: No

 ** SoftwareVersion **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-SoftwareVersion"></a>
The software version of Microsoft SQL Server.
Type: String
Required: No

 ** TransparentDataEncryptionEnabled **   <a name="Backup-Type-BKE_ResourceTargetMetadataForMssqlDatabase-TransparentDataEncryptionEnabled"></a>
Specifies whether transparent data encryption is enabled for the database.
Type: Boolean
Required: No

## See Also
<a name="API_BKE_ResourceTargetMetadataForMssqlDatabase_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceTargetMetadataForMssqlDatabase)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceTargetMetadataForMssqlDatabase)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceTargetMetadataForMssqlDatabase)
