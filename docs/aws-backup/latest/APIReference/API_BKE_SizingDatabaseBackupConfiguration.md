---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_SizingDatabaseBackupConfiguration.html
---

# SizingDatabaseBackupConfiguration

The database backup configuration used to calculate appliance sizing recommendations.

## Contents
<a name="API_BKE_SizingDatabaseBackupConfiguration_Contents"></a>

 ** BackupRules **   <a name="Backup-Type-BKE_SizingDatabaseBackupConfiguration-BackupRules"></a>
The backup rules used in the sizing calculation.
Type: Array of [SizingBackupRule](API_BKE_SizingBackupRule.md) objects
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Required: Yes

 ** FullBackupAfterDays **   <a name="Backup-Type-BKE_SizingDatabaseBackupConfiguration-FullBackupAfterDays"></a>
The full backup threshold used in the sizing calculation, in days.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 31.
Required: Yes

 ** LogChangeRatePercent **   <a name="Backup-Type-BKE_SizingDatabaseBackupConfiguration-LogChangeRatePercent"></a>
The amount of transaction log data that the database generates each day, as a percentage of the database size. Required when a backup rule has `EnableContinuousBackup` set to `true`, and not allowed otherwise.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1000.
Required: No

## See Also
<a name="API_BKE_SizingDatabaseBackupConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/SizingDatabaseBackupConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/SizingDatabaseBackupConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/SizingDatabaseBackupConfiguration)
