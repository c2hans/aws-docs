---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_SizingNasBackupConfiguration.html
---

# SizingNasBackupConfiguration

The network-attached storage (NAS) backup configuration used to calculate appliance sizing recommendations.

## Contents
<a name="API_BKE_SizingNasBackupConfiguration_Contents"></a>

 ** BackupRules **   <a name="Backup-Type-BKE_SizingNasBackupConfiguration-BackupRules"></a>
The backup rules used in the sizing calculation.
Type: Array of [SizingBackupRule](API_BKE_SizingBackupRule.md) objects
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Required: Yes

 ** DataProfile **   <a name="Backup-Type-BKE_SizingNasBackupConfiguration-DataProfile"></a>
The data profile of the network-attached storage (NAS) workload used in the sizing calculation.
Type: String
Valid Values: `STANDARD | STRUCTURED | NON_DEDUPABLE`
Required: Yes

 ** InitialFileCountInMillions **   <a name="Backup-Type-BKE_SizingNasBackupConfiguration-InitialFileCountInMillions"></a>
The initial number of files in the network-attached storage (NAS) workload, in millions.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 100000.
Required: Yes

## See Also
<a name="API_BKE_SizingNasBackupConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/SizingNasBackupConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/SizingNasBackupConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/SizingNasBackupConfiguration)
