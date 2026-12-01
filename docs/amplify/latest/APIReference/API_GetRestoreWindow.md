---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetRestoreWindow.html
---

# GetRestoreWindow

Returns the point-in-time restore window for the production branch. The window is the range of times that you can specify in a RestoreBranch request. The latest restorable time advances continuously. If no restore window is available yet, for example because the production branch has no completed deployment, the response omits both times.

## Request Syntax
<a name="API_GetRestoreWindow_RequestSyntax"></a>

```
GET /branches/restore-window?branchArn={{BranchArn}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetRestoreWindow_RequestParameters"></a>

The request uses the following URI parameters.

 ** [BranchArn](#API_GetRestoreWindow_RequestSyntax) **   <a name="amplifygen3-GetRestoreWindow-request-uri-BranchArn"></a>
The Amazon Resource Name (ARN) of the production branch of the Production environment. Other branches can't be restored.
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: Yes

## Request Body
<a name="API_GetRestoreWindow_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetRestoreWindow_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "EarliestRestorableTime": number,
   "LatestRestorableTime": number
}
```

## Response Elements
<a name="API_GetRestoreWindow_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [EarliestRestorableTime](#API_GetRestoreWindow_ResponseSyntax) **   <a name="amplifygen3-GetRestoreWindow-response-EarliestRestorableTime"></a>
The earliest time that you can restore the production branch to. Absent when no restore window is available yet.
Type: Timestamp

 ** [LatestRestorableTime](#API_GetRestoreWindow_ResponseSyntax) **   <a name="amplifygen3-GetRestoreWindow-response-LatestRestorableTime"></a>
The latest time that you can restore the production branch to. Absent when no restore window is available yet.
Type: Timestamp

## Errors
<a name="API_GetRestoreWindow_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** InternalServerException **
An internal error occurred. Retry the request.
 ** message **
A message that describes the error.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource was not found.
 ** message **
A message that describes the error.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because the request rate exceeds the allowed limit.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the service quota that caused the throttling.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
 ** serviceCode **
The code of the service that the quota belongs to.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters or is otherwise malformed.
 ** message **
A message that describes the error.
HTTP Status Code: 400

## See Also
<a name="API_GetRestoreWindow_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetRestoreWindow)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetRestoreWindow)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetRestoreWindow)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetRestoreWindow)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetRestoreWindow)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetRestoreWindow)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetRestoreWindow)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetRestoreWindow)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetRestoreWindow)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetRestoreWindow)
