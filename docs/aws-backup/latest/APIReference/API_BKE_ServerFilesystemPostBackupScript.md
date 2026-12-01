---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ServerFilesystemPostBackupScript.html
---

# ServerFilesystemPostBackupScript

Script to run after a backup.

## Contents
<a name="API_BKE_ServerFilesystemPostBackupScript_Contents"></a>

 ** ScriptPath **   <a name="Backup-Type-BKE_ServerFilesystemPostBackupScript-ScriptPath"></a>
A relative path to a script within the `user_scripts` folder in the agent installation directory on the server.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** ScriptParams **   <a name="Backup-Type-BKE_ServerFilesystemPostBackupScript-ScriptParams"></a>
The parameters to pass to the backup script.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** TimeoutInMinutes **   <a name="Backup-Type-BKE_ServerFilesystemPostBackupScript-TimeoutInMinutes"></a>
The timeout for the backup script, in minutes.
Type: Integer
Valid Range: Minimum value of 1.
Required: No

## See Also
<a name="API_BKE_ServerFilesystemPostBackupScript_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ServerFilesystemPostBackupScript)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ServerFilesystemPostBackupScript)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ServerFilesystemPostBackupScript)
