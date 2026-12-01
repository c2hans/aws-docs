---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_BKE_UpdateResourceTarget.html
---

# UpdateResourceTarget

Updates the name or backup configuration of the specified resource target.

## Request Syntax
<a name="API_BKE_UpdateResourceTarget_RequestSyntax"></a>

```
PATCH /resources/targets/{{Arn}} HTTP/1.1
Content-type: application/json

{
   "Name": "{{string}}",
   "TargetConfiguration": { ... },
   "TargetConfigurationSource": "{{string}}"
}
```

## URI Request Parameters
<a name="API_BKE_UpdateResourceTarget_RequestParameters"></a>

The request uses the following URI parameters.

 ** [Arn](#API_BKE_UpdateResourceTarget_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceTarget-request-uri-Arn"></a>
The Amazon Resource Name (ARN) of the resource target.
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-target:[a-z0-9-]{1,30}/[a-z0-9]{1,36}`
Required: Yes

## Request Body
<a name="API_BKE_UpdateResourceTarget_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [Name](#API_BKE_UpdateResourceTarget_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceTarget-request-Name"></a>
The name of the resource target.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 64.
Pattern: `[\p{L}\p{Z}\p{N}_.:/=+\-@]*`
Required: No

 ** [TargetConfiguration](#API_BKE_UpdateResourceTarget_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceTarget-request-TargetConfiguration"></a>
The backup configuration for the resource target.
Type: [ResourceTargetConfiguration](API_BKE_ResourceTargetConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** [TargetConfigurationSource](#API_BKE_UpdateResourceTarget_RequestSyntax) **   <a name="Backup-BKE_UpdateResourceTarget-request-TargetConfigurationSource"></a>
The source of the resource target's backup configuration.
Type: String
Valid Values: `PROVIDER | TARGET`
Required: No

## Response Syntax
<a name="API_BKE_UpdateResourceTarget_ResponseSyntax"></a>

```
HTTP/1.1 200
```

## Response Elements
<a name="API_BKE_UpdateResourceTarget_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_BKE_UpdateResourceTarget_Errors"></a>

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
<a name="API_BKE_UpdateResourceTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/backup-external-2026-01-01/UpdateResourceTarget)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/backup-external-2026-01-01/UpdateResourceTarget)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-external-2026-01-01/UpdateResourceTarget)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/backup-external-2026-01-01/UpdateResourceTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-external-2026-01-01/UpdateResourceTarget)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/backup-external-2026-01-01/UpdateResourceTarget)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/backup-external-2026-01-01/UpdateResourceTarget)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/backup-external-2026-01-01/UpdateResourceTarget)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/backup-external-2026-01-01/UpdateResourceTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-external-2026-01-01/UpdateResourceTarget)
