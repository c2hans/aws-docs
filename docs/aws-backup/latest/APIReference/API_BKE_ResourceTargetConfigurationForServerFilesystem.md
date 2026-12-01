---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ResourceTargetConfigurationForServerFilesystem.html
---

# ResourceTargetConfigurationForServerFilesystem

The backup configuration for a server filesystem.

## Contents
<a name="API_BKE_ResourceTargetConfigurationForServerFilesystem_Contents"></a>

 ** BackupConsistency **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForServerFilesystem-BackupConsistency"></a>
Backup consistency behavior for a server filesystem backup. CRASH\_CONSISTENT\_\* is only applicable to Windows servers.
Type: String
Valid Values: `NON_CONSISTENT | CRASH_CONSISTENT | CRASH_CONSISTENT_FALLBACK_TO_NON_CONSISTENT`
Required: No

 ** PostBackupScript **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForServerFilesystem-PostBackupScript"></a>
Script to run after a backup.
Type: [ServerFilesystemPostBackupScript](API_BKE_ServerFilesystemPostBackupScript.md) object
Required: No

 ** PreBackupScript **   <a name="Backup-Type-BKE_ResourceTargetConfigurationForServerFilesystem-PreBackupScript"></a>
Script to run before a backup.
Type: [ServerFilesystemPreBackupScript](API_BKE_ServerFilesystemPreBackupScript.md) object
Required: No

## See Also
<a name="API_BKE_ResourceTargetConfigurationForServerFilesystem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ResourceTargetConfigurationForServerFilesystem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ResourceTargetConfigurationForServerFilesystem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ResourceTargetConfigurationForServerFilesystem)
