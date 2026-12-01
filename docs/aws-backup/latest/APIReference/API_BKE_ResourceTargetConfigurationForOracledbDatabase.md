---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceTargetConfigurationForOracledbDatabase.html
---

# ResourceTargetConfigurationForOracledbDatabase

The backup configuration for an Oracle database.

## Contents
<a name="API_BKE_ResourceTargetConfigurationForOracledbDatabase_Contents"></a>

 ** FullBackupAfterDays **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForOracledbDatabase-FullBackupAfterDays"></a>
A required threshold, in days, that decides whether a backup job takes a full or an incremental backup. When an on-demand or scheduled backup job runs, the job takes a full backup if the target's most recent full backup is older than this many days; otherwise it takes an incremental backup, falling back to a full backup if an incremental is not possible.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 31.
Required: Yes

 ** BackupChannelCount **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForOracledbDatabase-BackupChannelCount"></a>
The number of backup channels to use for the Oracle database.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 255.
Required: No

 ** BackupNodeHostName **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForOracledbDatabase-BackupNodeHostName"></a>
Hostname of the node to use as the backup leader.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 253.
Pattern: `[a-zA-Z0-9._-]+`
Required: No

 ** FullBackupAfterScheduleExpression **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForOracledbDatabase-FullBackupAfterScheduleExpression"></a>
An optional schedule expression that decides whether a backup job takes a full or an incremental backup. When a backup job runs, the job takes a full backup if none has been taken since the most recent point this expression matched. It is evaluated alongside `FullBackupAfterDays`; if either matches, a full backup is taken. This is not a backup schedule and does not start backup jobs. Only cron expressions are supported. Example: `cron(0 3 ? * SUN *)` for every Sunday at 03:00 UTC.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `cron\([^()]+\)`
Required: No

 ** LogBackupFrequencyInMinutes **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForOracledbDatabase-LogBackupFrequencyInMinutes"></a>
If log backup is enabled, the frequency for log backup in minutes
Type: Integer
Valid Range: Minimum value of 15. Maximum value of 1440.
Required: No

 ** LogRetentionOnHostInHours **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForOracledbDatabase-LogRetentionOnHostInHours"></a>
The log retention period for the host in hours.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

## See Also
<a name="API_BKE_ResourceTargetConfigurationForOracledbDatabase_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceTargetConfigurationForOracledbDatabase)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceTargetConfigurationForOracledbDatabase)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceTargetConfigurationForOracledbDatabase)
