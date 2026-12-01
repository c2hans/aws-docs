---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_SizingBackupRule.html
---

# SizingBackupRule

Describes a backup rule used to calculate appliance sizing recommendations.

## Contents
<a name="API_BKE_SizingBackupRule_Contents"></a>

 ** DeleteAfterDays **   <a name="Backup-Type-BKE_SizingBackupRule-DeleteAfterDays"></a>
The backup retention period used in the sizing calculation, in days.
Type: Long
Valid Range: Minimum value of 1. Maximum value of 36500.
Required: No

 ** EnableContinuousBackup **   <a name="Backup-Type-BKE_SizingBackupRule-EnableContinuousBackup"></a>
Specifies whether continuous backup is included in the sizing calculation.
Type: Boolean
Required: No

 ** Frequency **   <a name="Backup-Type-BKE_SizingBackupRule-Frequency"></a>
The interval between backups, in the units specified by `FrequencyUnit`. Specify `Frequency` and `FrequencyUnit` together.
Type: Integer
Valid Range: Minimum value of 1.
Required: No

 ** FrequencyUnit **   <a name="Backup-Type-BKE_SizingBackupRule-FrequencyUnit"></a>
The unit of the backup frequency specified by `Frequency`.
Type: String
Valid Values: `HOURS | DAYS | WEEKS | MONTHS | YEARS`
Required: No

 ** LogBackupFrequencyInMinutes **   <a name="Backup-Type-BKE_SizingBackupRule-LogBackupFrequencyInMinutes"></a>
The interval between log backups used in the sizing calculation, in minutes.
Type: Integer
Valid Range: Minimum value of 15. Maximum value of 1440.
Required: No

## See Also
<a name="API_BKE_SizingBackupRule_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/SizingBackupRule)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/SizingBackupRule)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/SizingBackupRule)
