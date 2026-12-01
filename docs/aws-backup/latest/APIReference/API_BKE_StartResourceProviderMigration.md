---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_StartResourceProviderMigration.html
---

# StartResourceProviderMigration

Starts migration of the specified resource provider to another appliance. Returns the date and time that migration started.

## Request Syntax
<a name="API_BKE_StartResourceProviderMigration_RequestSyntax"></a>

```
PUT /resources/providers/{{Arn}}/migrate HTTP/1.1
Content-type: application/json

{
   "DestinationApplianceArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_BKE_StartResourceProviderMigration_RequestParameters"></a>

The request uses the following URI parameters.

 ** [Arn](#API_BKE_StartResourceProviderMigration_RequestSyntax) **   <a name="Backup-BKE_StartResourceProviderMigration-request-uri-Arn"></a>
The Amazon Resource Name (ARN) of the resource provider.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}`
Required: Yes

## Request Body
<a name="API_BKE_StartResourceProviderMigration_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [DestinationApplianceArn](#API_BKE_StartResourceProviderMigration_RequestSyntax) **   <a name="Backup-BKE_StartResourceProviderMigration-request-DestinationApplianceArn"></a>
The Amazon Resource Name (ARN) of the appliance to which the resource provider is migrated.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}`
Required: Yes

## Response Syntax
<a name="API_BKE_StartResourceProviderMigration_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "MigrationStartedAt": number
}
```

## Response Elements
<a name="API_BKE_StartResourceProviderMigration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [MigrationStartedAt](#API_BKE_StartResourceProviderMigration_ResponseSyntax) **   <a name="Backup-BKE_StartResourceProviderMigration-response-MigrationStartedAt"></a>
The date and time that migration of the resource provider started.
Type: Timestamp

## Errors
<a name="API_BKE_StartResourceProviderMigration_Errors"></a>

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
<a name="API_BKE_StartResourceProviderMigration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/StartResourceProviderMigration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/StartResourceProviderMigration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/StartResourceProviderMigration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/StartResourceProviderMigration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/StartResourceProviderMigration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/StartResourceProviderMigration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/StartResourceProviderMigration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/StartResourceProviderMigration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/StartResourceProviderMigration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/StartResourceProviderMigration)
