---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_RevokeApiKey.html
---

# RevokeApiKey

Revokes an API key for a branch. A revoked key has a status of INACTIVE and is rejected. You can't reactivate a revoked key, and Amplify doesn't create a replacement key. Revoking a key that is already revoked succeeds and leaves the key INACTIVE.

## Request Syntax
<a name="API_RevokeApiKey_RequestSyntax"></a>

```
POST /branches/api-keys/{{ApiKeyId}}/revoke HTTP/1.1
Content-type: application/json

{
   "BranchArn": "{{string}}"
}
```

## URI Request Parameters
<a name="API_RevokeApiKey_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ApiKeyId](#API_RevokeApiKey_RequestSyntax) **   <a name="amplifygen3-RevokeApiKey-request-uri-ApiKeyId"></a>
The ID of the API key to revoke.
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

## Request Body
<a name="API_RevokeApiKey_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [BranchArn](#API_RevokeApiKey_RequestSyntax) **   <a name="amplifygen3-RevokeApiKey-request-BranchArn"></a>
The Amazon Resource Name (ARN) of the branch that the API key belongs to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: Yes

## Response Syntax
<a name="API_RevokeApiKey_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "ApiKeyId": "string",
   "Status": "string"
}
```

## Response Elements
<a name="API_RevokeApiKey_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [ApiKeyId](#API_RevokeApiKey_ResponseSyntax) **   <a name="amplifygen3-RevokeApiKey-response-ApiKeyId"></a>
The ID of the API key that was revoked.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.

 ** [Status](#API_RevokeApiKey_ResponseSyntax) **   <a name="amplifygen3-RevokeApiKey-response-Status"></a>
The status of the API key after the request. The status is always INACTIVE.
Type: String
Valid Values: `ACTIVE | INACTIVE`

## Errors
<a name="API_RevokeApiKey_Errors"></a>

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
<a name="API_RevokeApiKey_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/RevokeApiKey)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/RevokeApiKey)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/RevokeApiKey)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/RevokeApiKey)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/RevokeApiKey)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/RevokeApiKey)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/RevokeApiKey)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/RevokeApiKey)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/RevokeApiKey)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/RevokeApiKey)
