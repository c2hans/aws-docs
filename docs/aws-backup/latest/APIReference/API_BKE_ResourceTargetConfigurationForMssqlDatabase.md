---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceTargetConfigurationForMssqlDatabase.html
---

# ResourceTargetConfigurationForMssqlDatabase

The backup configuration for a Microsoft SQL Server database.

## Contents
<a name="API_BKE_ResourceTargetConfigurationForMssqlDatabase_Contents"></a>

 ** FullBackupAfterDays **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForMssqlDatabase-FullBackupAfterDays"></a>
A required threshold, in days, that decides whether a backup job takes a full or an incremental backup. When an on-demand or scheduled backup job runs, the job takes a full backup if the target's most recent full backup is older than this many days; otherwise it takes an incremental backup, falling back to a full backup if an incremental is not possible.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 31.
Required: Yes

 ** IsCopyOnlyFull **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForMssqlDatabase-IsCopyOnlyFull"></a>
Whether to take a copy-only backup, which does not disturb the normal backup sequence (it does not reset the differential base or truncate the transaction log). Used during migration from another backup solution.
Type: Boolean
Required: Yes

 ** BackupStreamCount **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForMssqlDatabase-BackupStreamCount"></a>
Number of parallel streams to use for the backup.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 8.
Required: No

 ** FullBackupAfterScheduleExpression **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForMssqlDatabase-FullBackupAfterScheduleExpression"></a>
An optional schedule expression that decides whether a backup job takes a full or an incremental backup. When a backup job runs, the job takes a full backup if none has been taken since the most recent point this expression matched. It is evaluated alongside `FullBackupAfterDays`; if either matches, a full backup is taken. This is not a backup schedule and does not start backup jobs. Only cron expressions are supported. Example: `cron(0 3 ? * SUN *)` for every Sunday at 03:00 UTC.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `cron\([^()]+\)`
Required: No

 ** LogBackupFrequencyInMinutes **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForMssqlDatabase-LogBackupFrequencyInMinutes"></a>
If log backup is enabled, the frequency for log backup in minutes
Type: Integer
Valid Range: Minimum value of 15. Maximum value of 1440.
Required: No

## See Also
<a name="API_BKE_ResourceTargetConfigurationForMssqlDatabase_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceTargetConfigurationForMssqlDatabase)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceTargetConfigurationForMssqlDatabase)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceTargetConfigurationForMssqlDatabase)
