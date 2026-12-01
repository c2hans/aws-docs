---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ResetCache.html
---

# ResetCache

Removes cached content for a deployment of an environment by cache tag.

## Request Syntax
<a name="API_ResetCache_RequestSyntax"></a>

```
POST /runtime/reset-cache HTTP/1.1
Content-type: application/json

{
   "AppName": "{{string}}",
   "CacheTags": [ "{{string}}" ],
   "DeploymentId": "{{string}}",
   "EnvironmentName": "{{string}}"
}
```

## URI Request Parameters
<a name="API_ResetCache_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_ResetCache_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [AppName](#API_ResetCache_RequestSyntax) **   <a name="amplifygen3-ResetCache-request-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [CacheTags](#API_ResetCache_RequestSyntax) **   <a name="amplifygen3-ResetCache-request-CacheTags"></a>
The cache tags that identify the content to remove.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 128 items.
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** [DeploymentId](#API_ResetCache_RequestSyntax) **   <a name="amplifygen3-ResetCache-request-DeploymentId"></a>
The ID of the deployment.
Type: String
Length Constraints: Fixed length of 10.
Pattern: `[a-z0-9]{10}`
Required: Yes

 ** [EnvironmentName](#API_ResetCache_RequestSyntax) **   <a name="amplifygen3-ResetCache-request-EnvironmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Response Syntax
<a name="API_ResetCache_ResponseSyntax"></a>

```
HTTP/1.1 202
```

## Response Elements
<a name="API_ResetCache_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response with an empty HTTP body.

## Errors
<a name="API_ResetCache_Errors"></a>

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
<a name="API_ResetCache_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/ResetCache)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/ResetCache)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ResetCache)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/ResetCache)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ResetCache)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/ResetCache)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/ResetCache)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/ResetCache)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/ResetCache)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ResetCache)
