---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetApiKey.html
---

# GetApiKey

Returns an API key for a branch, including the key value. The key value is a credential. Store it securely and don't log it.

## Request Syntax
<a name="API_GetApiKey_RequestSyntax"></a>

```
GET /branches/api-keys/{{ApiKeyId}}?branchArn={{BranchArn}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetApiKey_RequestParameters"></a>

The request uses the following URI parameters.

 ** [ApiKeyId](#API_GetApiKey_RequestSyntax) **   <a name="amplifygen3-GetApiKey-request-uri-ApiKeyId"></a>
The ID of the API key to return.
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** [BranchArn](#API_GetApiKey_RequestSyntax) **   <a name="amplifygen3-GetApiKey-request-uri-BranchArn"></a>
The Amazon Resource Name (ARN) of the branch that the API key belongs to.
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: Yes

## Request Body
<a name="API_GetApiKey_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetApiKey_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "ApiKey": "string",
   "ApiKeyId": "string",
   "CreatedAt": number,
   "Status": "string",
   "UpdatedAt": number
}
```

## Response Elements
<a name="API_GetApiKey_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [ApiKey](#API_GetApiKey_ResponseSyntax) **   <a name="amplifygen3-GetApiKey-response-ApiKey"></a>
The value of the API key. The key value is a credential. Store it securely and don't log it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.

 ** [ApiKeyId](#API_GetApiKey_ResponseSyntax) **   <a name="amplifygen3-GetApiKey-response-ApiKeyId"></a>
The ID of the API key. Use the ID to identify the key when you list or revoke keys.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.

 ** [CreatedAt](#API_GetApiKey_ResponseSyntax) **   <a name="amplifygen3-GetApiKey-response-CreatedAt"></a>
The time at which the API key was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [Status](#API_GetApiKey_ResponseSyntax) **   <a name="amplifygen3-GetApiKey-response-Status"></a>
The status of the API key.
Type: String
Valid Values: `ACTIVE | INACTIVE`

 ** [UpdatedAt](#API_GetApiKey_ResponseSyntax) **   <a name="amplifygen3-GetApiKey-response-UpdatedAt"></a>
The time at which the API key was last updated. The value is in ISO-8601 format. For a key that was never updated, this is the same as the creation time.
Type: Timestamp

## Errors
<a name="API_GetApiKey_Errors"></a>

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
<a name="API_GetApiKey_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetApiKey)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetApiKey)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetApiKey)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetApiKey)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetApiKey)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetApiKey)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetApiKey)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetApiKey)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetApiKey)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetApiKey)
