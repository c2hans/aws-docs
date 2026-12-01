---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_CancelGradualRollout.html
---

# CancelGradualRollout

Cancels an in-progress gradual rollout for an alias of an environment and returns traffic to the previous deployment.

## Request Syntax
<a name="API_CancelGradualRollout_RequestSyntax"></a>

```
POST /apps/{{AppName}}/environments/{{EnvironmentName}}/aliases/{{AliasName}}/rollout/cancel HTTP/1.1
```

## URI Request Parameters
<a name="API_CancelGradualRollout_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AliasName](#API_CancelGradualRollout_RequestSyntax) **   <a name="amplifygen3-CancelGradualRollout-request-uri-AliasName"></a>
The name of the alias.
Length Constraints: Minimum length of 2. Maximum length of 128.
Pattern: `[a-z0-9][a-z0-9-]*[a-z0-9]`
Required: Yes

 ** [AppName](#API_CancelGradualRollout_RequestSyntax) **   <a name="amplifygen3-CancelGradualRollout-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [EnvironmentName](#API_CancelGradualRollout_RequestSyntax) **   <a name="amplifygen3-CancelGradualRollout-request-uri-EnvironmentName"></a>
The name of the environment.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_CancelGradualRollout_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_CancelGradualRollout_ResponseSyntax"></a>

```
HTTP/1.1 200
```

## Response Elements
<a name="API_CancelGradualRollout_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_CancelGradualRollout_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource.
 ** message **
A message that describes the error.
HTTP Status Code: 409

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
<a name="API_CancelGradualRollout_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/CancelGradualRollout)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/CancelGradualRollout)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/CancelGradualRollout)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/CancelGradualRollout)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/CancelGradualRollout)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/CancelGradualRollout)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/CancelGradualRollout)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/CancelGradualRollout)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/CancelGradualRollout)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/CancelGradualRollout)
