---
source_url: https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetTemporaryGlueFunctionCredentials.html
---

# GetTemporaryGlueFunctionCredentials

Returns temporary credentials that you can use to download the artifacts of a user-defined function whose `GovernanceMode` is `LAKE_FORMATION`. AWS Lake Formation assumes the role that you registered for the function's `ArtifactLocation`. The credentials have read-only access to that location in Amazon S3.

To use this operation, you must have the `EXECUTE` permission on the function.

## Request Syntax
<a name="API_GetTemporaryGlueFunctionCredentials_RequestSyntax"></a>

```
POST /GetTemporaryGlueFunctionCredentials HTTP/1.1
Content-type: application/json

{
   "AuditContext": {
      "AdditionalAuditContext": "{{string}}"
   },
   "UserDefinedFunctionArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_GetTemporaryGlueFunctionCredentials_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_GetTemporaryGlueFunctionCredentials_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [AuditContext](#API_GetTemporaryGlueFunctionCredentials_RequestSyntax) **   <a name="lakeformation-GetTemporaryGlueFunctionCredentials-request-AuditContext"></a>
Context for the request, such as the column names and query ID, that Lake Formation uses for auditing.
Type: [AuditContext](API_AuditContext.md) object
Required: No

 ** [UserDefinedFunctionArn](#API_GetTemporaryGlueFunctionCredentials_RequestSyntax) **   <a name="lakeformation-GetTemporaryGlueFunctionCredentials-request-UserDefinedFunctionArn"></a>
The ARN of the user-defined function whose artifacts you want to download, in the format `arn:aws:glue:region:account-id:userDefinedFunction/database-name/function-name `.
Type: String
Required: Yes

## Response Syntax
<a name="API_GetTemporaryGlueFunctionCredentials_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "AccessKeyId": "string",
   "Expiration": number,
   "SecretAccessKey": "string",
   "SessionToken": "string"
}
```

## Response Elements
<a name="API_GetTemporaryGlueFunctionCredentials_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AccessKeyId](#API_GetTemporaryGlueFunctionCredentials_ResponseSyntax) **   <a name="lakeformation-GetTemporaryGlueFunctionCredentials-response-AccessKeyId"></a>
The access key ID for the temporary credentials.
Type: String

 ** [Expiration](#API_GetTemporaryGlueFunctionCredentials_ResponseSyntax) **   <a name="lakeformation-GetTemporaryGlueFunctionCredentials-response-Expiration"></a>
The date and time when the temporary credentials expire.
Type: Timestamp

 ** [SecretAccessKey](#API_GetTemporaryGlueFunctionCredentials_ResponseSyntax) **   <a name="lakeformation-GetTemporaryGlueFunctionCredentials-response-SecretAccessKey"></a>
The secret key for the temporary credentials.
Type: String

 ** [SessionToken](#API_GetTemporaryGlueFunctionCredentials_ResponseSyntax) **   <a name="lakeformation-GetTemporaryGlueFunctionCredentials-response-SessionToken"></a>
The session token for the temporary credentials.
Type: String

## Errors
<a name="API_GetTemporaryGlueFunctionCredentials_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
Access to a resource was denied.
 ** Message **
A message describing the problem.
HTTP Status Code: 403

 ** EntityNotFoundException **
A specified entity does not exist.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** GlueEncryptionException **
An encryption operation failed.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** InternalServiceException **
An internal service error occurred.
 ** Message **
A message describing the problem.
HTTP Status Code: 500

 ** InvalidInputException **
The input provided was not valid.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

 ** OperationTimeoutException **
The operation timed out.
 ** Message **
A message describing the problem.
HTTP Status Code: 400

## See Also
<a name="API_GetTemporaryGlueFunctionCredentials_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/lakeformation-2017-03-31/GetTemporaryGlueFunctionCredentials)
