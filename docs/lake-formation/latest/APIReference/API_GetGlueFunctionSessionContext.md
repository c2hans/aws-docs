---
source_url: https://docs.aws.amazon.com/lake-formation/latest/APIReference/API_GetGlueFunctionSessionContext.html
---

# GetGlueFunctionSessionContext

Returns a session context for one or more user-defined functions that an integrated analytics engine runs together in a job. You must have the `EXECUTE` permission on every function in the list.

While the session context is in use, if you don't have full `SELECT` permission on a table, the job can read the table only if every function in the session has the `SELECT` permission on it. AWS Lake Formation enforces this check.

To use this operation, you must have the `lakeformation:GetDataAccess` permission.

## Request Syntax
<a name="API_GetGlueFunctionSessionContext_RequestSyntax"></a>

```
POST /GetGlueFunctionSessionContext HTTP/1.1
Content-type: application/json

{
   "DurationSeconds": {{number}},
   "UserDefinedFunctionArns": [ "{{string}}" ]
}
```

## URI Request Parameters
<a name="API_GetGlueFunctionSessionContext_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_GetGlueFunctionSessionContext_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [DurationSeconds](#API_GetGlueFunctionSessionContext_RequestSyntax) **   <a name="lakeformation-GetGlueFunctionSessionContext-request-DurationSeconds"></a>
The number of seconds the session context is valid. The default is 86,400 (24 hours).
Type: Integer
Valid Range: Minimum value of 60. Maximum value of 86400.
Required: No

 ** [UserDefinedFunctionArns](#API_GetGlueFunctionSessionContext_RequestSyntax) **   <a name="lakeformation-GetGlueFunctionSessionContext-request-UserDefinedFunctionArns"></a>
The ARNs of one or more user-defined functions to include in the session context, each in the format `arn:aws:glue:region:account-id:userDefinedFunction/database-name/function-name `.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 1000 items.
Required: Yes

## Response Syntax
<a name="API_GetGlueFunctionSessionContext_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Expiration": number,
   "SessionContextId": "string"
}
```

## Response Elements
<a name="API_GetGlueFunctionSessionContext_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Expiration](#API_GetGlueFunctionSessionContext_ResponseSyntax) **   <a name="lakeformation-GetGlueFunctionSessionContext-response-Expiration"></a>
The date and time when the session context expires.
Type: Timestamp

 ** [SessionContextId](#API_GetGlueFunctionSessionContext_ResponseSyntax) **   <a name="lakeformation-GetGlueFunctionSessionContext-response-SessionContextId"></a>
The ID of the session context.
Type: String

## Errors
<a name="API_GetGlueFunctionSessionContext_Errors"></a>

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
<a name="API_GetGlueFunctionSessionContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/lakeformation-2017-03-31/GetGlueFunctionSessionContext)
