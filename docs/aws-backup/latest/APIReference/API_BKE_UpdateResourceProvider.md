---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_UpdateResourceProvider.html
---

# UpdateResourceProvider

Updates the configuration of the specified resource provider.

## Request Syntax
<a name="API_BKE_UpdateResourceProvider_RequestSyntax"></a>

```
PATCH /resources/providers/{{Arn}} HTTP/1.1
Content-type: application/json

{
   "AutoDeleteNotFoundTargetsAfterDays": {{number}},
   "Name": "{{string}}",
   "ProviderConfiguration": { ... },
   "SecretConfigurationArn": "{{string}}",
   "TargetConfiguration": {
      "MssqlDatabase": {
         "BackupStreamCount": {{number}},
         "FullBackupAfterDays": {{number}},
         "FullBackupAfterScheduleExpression": "{{string}}",
         "IsCopyOnlyFull": {{boolean}},
         "LogBackupFrequencyInMinutes": {{number}}
      },
      "NasFilesystem": {
         "AllowUnencryptedDataTransfer": {{boolean}}
      },
      "OracledbDatabase": {
         "BackupChannelCount": {{number}},
         "BackupNodeHostName": "{{string}}",
         "FullBackupAfterDays": {{number}},
         "FullBackupAfterScheduleExpression": "{{string}}",
         "LogBackupFrequencyInMinutes": {{number}},
         "LogRetentionOnHostInHours": {{number}}
      },
      "ServerFilesystem": {
         "BackupConsistency": "{{string}}",
         "PostBackupScript": {
            "ScriptParams": "{{string}}",
            "ScriptPath": "{{string}}",
            "TimeoutInMinutes": {{number}}
         },
         "PreBackupScript": {
            "ContinueBackupOnScriptFailure": {{boolean}},
            "ScriptParams": "{{string}}",
            "ScriptPath": "{{string}}",
            "TimeoutInMinutes": {{number}}
         }
      },
      "VmwareVm": {
         "BackupConsistency": "{{string}}"
      }
   },
   "TargetTagKeysToSync": [ "{{string}}" ],
   "TargetTagsOnCreate": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_BKE_UpdateResourceProvider_RequestParameters"></a>

The request uses the following URI parameters.

 ** [Arn](#API_BKE_UpdateResourceProvider_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceProvider-request-uri-Arn"></a>
The Amazon Resource Name (ARN) of the resource provider.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}`
Required: Yes

## Request Body
<a name="API_BKE_UpdateResourceProvider_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [AutoDeleteNotFoundTargetsAfterDays](#API_BKE_UpdateResourceProvider_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceProvider-request-AutoDeleteNotFoundTargetsAfterDays"></a>
The number of days after which resource targets with a status of `NOT_FOUND` are automatically deleted. Specify `-1` to disable automatic deletion.
Type: Integer
Valid Range: Minimum value of -1.
Required: No

 ** [Name](#API_BKE_UpdateResourceProvider_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceProvider-request-Name"></a>
The name of the resource provider.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 64.
Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Required: No

 ** [ProviderConfiguration](#API_BKE_UpdateResourceProvider_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceProvider-request-ProviderConfiguration"></a>
The configuration of the resource provider.
Type: [ResourceProviderConfiguration](API_BKE_ResourceProviderConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** [SecretConfigurationArn](#API_BKE_UpdateResourceProvider_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceProvider-request-SecretConfigurationArn"></a>
The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `arn:aws[a-z0-9-]{0,30}:secretsmanager:[a-z0-9-]{1,30}:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]{1,512}`
Required: No

 ** [TargetConfiguration](#API_BKE_UpdateResourceProvider_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceProvider-request-TargetConfiguration"></a>
The default backup configurations for the resource provider's resource targets, by target type.
Type: [ResourceTargetConfigurations](API_BKE_ResourceTargetConfigurations.md) object
Required: No

 ** [TargetTagKeysToSync](#API_BKE_UpdateResourceProvider_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceProvider-request-TargetTagKeysToSync"></a>
The tag keys whose values are synchronized from external resources to their resource targets.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 100.
Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Required: No

 ** [TargetTagsOnCreate](#API_BKE_UpdateResourceProvider_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceProvider-request-TargetTagsOnCreate"></a>
The tags to apply when the resource provider's resource targets are created.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 10 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Required: No

## Response Syntax
<a name="API_BKE_UpdateResourceProvider_ResponseSyntax"></a>

```
HTTP/1.1 200
```

## Response Elements
<a name="API_BKE_UpdateResourceProvider_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_BKE_UpdateResourceProvider_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The request was denied because you do not have permission to perform the requested operation.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the specified resource.
HTTP Status Code: 409

 ** InternalServerException **
The request failed because of an internal server error.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified resource was not found.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because the request rate is too high.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters.
HTTP Status Code: 400

## See Also
<a name="API_BKE_UpdateResourceProvider_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/UpdateResourceProvider)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/UpdateResourceProvider)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/UpdateResourceProvider)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/UpdateResourceProvider)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/UpdateResourceProvider)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/UpdateResourceProvider)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/UpdateResourceProvider)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/UpdateResourceProvider)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/UpdateResourceProvider)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/UpdateResourceProvider)
