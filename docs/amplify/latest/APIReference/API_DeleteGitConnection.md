---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DeleteGitConnection.html
---

# DeleteGitConnection

Deletes a Git connection, so that the service can no longer access repositories through it. This operation doesn't remove the app installation or authorization from your Git provider account. To remove them, use your Git provider's settings. If the connection doesn't exist, the operation succeeds and does nothing.

## Request Syntax
<a name="API_DeleteGitConnection_RequestSyntax"></a>

```
DELETE /git-connections/connections?owner={{Owner}}&provider={{Provider}} HTTP/1.1
```

## URI Request Parameters
<a name="API_DeleteGitConnection_RequestParameters"></a>

The request uses the following URI parameters.

 ** [Owner](#API_DeleteGitConnection_RequestSyntax) **   <a name="amplifygen3-DeleteGitConnection-request-uri-Owner"></a>
The account that the Git connection is for. The value depends on the provider:
+ For GitHub, specify the user or organization name.
+ For GitLab, specify the user name.
To get this value, call ListGitConnections.
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

 ** [Provider](#API_DeleteGitConnection_RequestSyntax) **   <a name="amplifygen3-DeleteGitConnection-request-uri-Provider"></a>
The Git provider.
Valid Values: `GITHUB | GITLAB`
Required: Yes

## Request Body
<a name="API_DeleteGitConnection_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_DeleteGitConnection_ResponseSyntax"></a>

```
HTTP/1.1 204
```

## Response Elements
<a name="API_DeleteGitConnection_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 204 response with an empty HTTP body.

## Errors
<a name="API_DeleteGitConnection_Errors"></a>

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
<a name="API_DeleteGitConnection_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/DeleteGitConnection)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/DeleteGitConnection)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DeleteGitConnection)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/DeleteGitConnection)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DeleteGitConnection)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/DeleteGitConnection)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/DeleteGitConnection)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/DeleteGitConnection)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/DeleteGitConnection)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DeleteGitConnection)
