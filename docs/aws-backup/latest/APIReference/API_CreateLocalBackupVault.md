---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_CreateLocalBackupVault.html
---

# CreateLocalBackupVault

Creates a local backup vault for a backup appliance. A local backup vault represents, in the AWS Cloud, the backup storage on a backup appliance that runs in your own environment. Recovery points in a local backup vault are stored on the appliance.

Resources that you register with a backup appliance always back up to the appliance's local backup vault. To store those recovery points in the AWS Cloud, copy them to a backup vault or a logically air-gapped backup vault.

Each backup appliance can have one local backup vault. A local backup vault must be encrypted with a customer managed KMS key, and you can't change the key after you create the vault.

**Note**
Do not include sensitive data, such as passport numbers, in the name of a backup vault.

## Request Syntax
<a name="API_CreateLocalBackupVault_RequestSyntax"></a>

```
PUT /local-backup-vaults/{{backupVaultName}} HTTP/1.1
Content-type: application/json

{
   "ApplianceArn": "{{string}}",
   "BackupVaultTags": {
      "{{string}}" : "{{string}}"
   },
   "CreatorRequestId": "{{string}}",
   "EncryptionKeyArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_CreateLocalBackupVault_RequestParameters"></a>

The request uses the following URI parameters.

 ** [backupVaultName](#API_CreateLocalBackupVault_RequestSyntax) **   <a name="Backup-CreateLocalBackupVault-request-uri-BackupVaultName"></a>
The name of the local backup vault. The local backup vault represents, in the AWS Cloud, the backup storage on the backup appliance. Recovery points in a local backup vault are stored on the appliance, not in the AWS Cloud. Backup vault names are unique to the account used to create them and the AWS Region where they are created. They consist of letters, numbers, and hyphens.
Pattern: `^[a-zA-Z0-9\-\_]{2,50}$`
Required: Yes

## Request Body
<a name="API_CreateLocalBackupVault_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [ApplianceArn](#API_CreateLocalBackupVault_RequestSyntax) **   <a name="Backup-CreateLocalBackupVault-request-ApplianceArn"></a>
The Amazon Resource Name (ARN) of the backup appliance to associate with the local backup vault. The appliance must be activated and exist in the same account and Region. You cannot create a local backup vault for an appliance that is pending activation or being deleted.
Type: String
Required: Yes

 ** [BackupVaultTags](#API_CreateLocalBackupVault_RequestSyntax) **   <a name="Backup-CreateLocalBackupVault-request-BackupVaultTags"></a>
The tags to assign to the local backup vault.
Type: String to string map
Required: No

 ** [CreatorRequestId](#API_CreateLocalBackupVault_RequestSyntax) **   <a name="Backup-CreateLocalBackupVault-request-CreatorRequestId"></a>
A unique string that identifies the request and allows failed requests to be retried without the risk of running the operation twice. This parameter is optional.
If used, this parameter must contain 1 to 50 alphanumeric or '-\_.' characters.
Type: String
Required: No

 ** [EncryptionKeyArn](#API_CreateLocalBackupVault_RequestSyntax) **   <a name="Backup-CreateLocalBackupVault-request-EncryptionKeyArn"></a>
The ARN of the customer managed KMS key that is used to encrypt backups in the local backup vault; for example, `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`.
A local backup vault can't use an AWS owned key. You can't change the key after the vault is created.
Type: String
Required: Yes

## Response Syntax
<a name="API_CreateLocalBackupVault_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "BackupVaultArn": "string",
   "BackupVaultName": "string",
   "CreationDate": number
}
```

## Response Elements
<a name="API_CreateLocalBackupVault_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [BackupVaultArn](#API_CreateLocalBackupVault_ResponseSyntax) **   <a name="Backup-CreateLocalBackupVault-response-BackupVaultArn"></a>
An Amazon Resource Name (ARN) that uniquely identifies the local backup vault; for example, `arn:aws:backup:us-east-1:123456789012:backup-vault:aBackupVault`.
Type: String

 ** [BackupVaultName](#API_CreateLocalBackupVault_ResponseSyntax) **   <a name="Backup-CreateLocalBackupVault-response-BackupVaultName"></a>
The name of the local backup vault. Backup vault names are unique to the account used to create them and the Region where they are created.
Type: String
Pattern: `^[a-zA-Z0-9\-\_]{2,50}$`

 ** [CreationDate](#API_CreateLocalBackupVault_ResponseSyntax) **   <a name="Backup-CreateLocalBackupVault-response-CreationDate"></a>
The date and time when the local backup vault was created.
This value is in Unix format, Coordinated Universal Time (UTC), and accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087 AM.
Type: Timestamp

## Errors
<a name="API_CreateLocalBackupVault_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AlreadyExistsException **
The required resource already exists.
 ** Arn **

 ** Context **

 ** CreatorRequestId **

 ** Type **

HTTP Status Code: 400

 ** InvalidParameterValueException **
Indicates that something is wrong with a parameter's value. For example, the value is out of range.
 ** Context **

 ** Type **

HTTP Status Code: 400

 ** LimitExceededException **
A limit in the request has been exceeded; for example, a maximum number of items allowed in a request.
 ** Context **

 ** Type **

HTTP Status Code: 400

 ** MissingParameterValueException **
Indicates that a required parameter is missing.
 ** Context **

 ** Type **

HTTP Status Code: 400

 ** ResourceNotFoundException **
A resource that is required for the action doesn't exist.
 ** Context **

 ** Type **

HTTP Status Code: 400

 ** ServiceUnavailableException **
The request failed due to a temporary failure of the server.
 ** Context **

 ** Type **

HTTP Status Code: 500

## See Also
<a name="API_CreateLocalBackupVault_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-2018-11-15/CreateLocalBackupVault)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-2018-11-15/CreateLocalBackupVault)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-2018-11-15/CreateLocalBackupVault)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-2018-11-15/CreateLocalBackupVault)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-2018-11-15/CreateLocalBackupVault)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-2018-11-15/CreateLocalBackupVault)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-2018-11-15/CreateLocalBackupVault)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-2018-11-15/CreateLocalBackupVault)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-2018-11-15/CreateLocalBackupVault)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-2018-11-15/CreateLocalBackupVault)
