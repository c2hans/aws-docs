---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_SizingWorkload.html
---

# SizingWorkload

Describes a workload used to calculate appliance sizing recommendations.

## Contents
<a name="API_BKE_SizingWorkload_Contents"></a>

 ** AnnualGrowthRatePercent **   <a name="Backup-Type-BKE_SizingWorkload-AnnualGrowthRatePercent"></a>
The annual growth rate of the workload, as a percentage.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 500.
Required: Yes

 ** BackupConfiguration **   <a name="Backup-Type-BKE_SizingWorkload-BackupConfiguration"></a>
The backup configuration for the workload used in the sizing calculation.
Type: [SizingBackupConfiguration](API_BKE_SizingBackupConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** ChangeRatePercent **   <a name="Backup-Type-BKE_SizingWorkload-ChangeRatePercent"></a>
The percentage of the workload's data that changes each day.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 100.
Required: Yes

 ** InitialSizeTiB **   <a name="Backup-Type-BKE_SizingWorkload-InitialSizeTiB"></a>
The initial size of the workload, in tebibytes (TiB).
Type: Double
Valid Range: Minimum value of 0. Maximum value of 100000.
Required: Yes

 ** CompletionWindowMinutes **   <a name="Backup-Type-BKE_SizingWorkload-CompletionWindowMinutes"></a>
The backup completion window for the workload, in minutes.
Type: Integer
Valid Range: Minimum value of 120. Maximum value of 52560000.
Required: No

 ** EnableCopyToCloud **   <a name="Backup-Type-BKE_SizingWorkload-EnableCopyToCloud"></a>
Specifies whether copying backups to the cloud is included in the sizing calculation.
Type: Boolean
Required: No

## See Also
<a name="API_BKE_SizingWorkload_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/SizingWorkload)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/SizingWorkload)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/SizingWorkload)
