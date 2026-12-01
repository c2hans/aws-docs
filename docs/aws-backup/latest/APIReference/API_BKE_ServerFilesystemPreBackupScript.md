---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_ServerFilesystemPreBackupScript.html
---

# ServerFilesystemPreBackupScript

Script to run before a backup.

## Contents
<a name="API_BKE_ServerFilesystemPreBackupScript_Contents"></a>

 ** ContinueBackupOnScriptFailure **   <a name="Backup-Type-BKE_ServerFilesystemPreBackupScript-ContinueBackupOnScriptFailure"></a>
Specifies whether to continue the backup if the pre-backup script fails.
Type: Boolean
Required: Yes

 ** ScriptPath **   <a name="Backup-Type-BKE_ServerFilesystemPreBackupScript-ScriptPath"></a>
A relative path to a script within the `user_scripts` folder in the agent installation directory on the server.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** ScriptParams **   <a name="Backup-Type-BKE_ServerFilesystemPreBackupScript-ScriptParams"></a>
The parameters to pass to the backup script.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** TimeoutInMinutes **   <a name="Backup-Type-BKE_ServerFilesystemPreBackupScript-TimeoutInMinutes"></a>
The timeout for the backup script, in minutes.
Type: Integer
Valid Range: Minimum value of 1.
Required: No

## See Also
<a name="API_BKE_ServerFilesystemPreBackupScript_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/ServerFilesystemPreBackupScript)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/ServerFilesystemPreBackupScript)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/ServerFilesystemPreBackupScript)
