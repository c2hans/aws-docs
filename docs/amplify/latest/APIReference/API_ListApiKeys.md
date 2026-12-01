---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ListApiKeys.html
---

# ListApiKeys

Returns a list of the API keys for a branch. The response includes only the metadata for each key, not the key value. To get the value of a key, use GetApiKey.

## Request Syntax
<a name="API_ListApiKeys_RequestSyntax"></a>

```
GET /branches/api-keys?branchArn={{BranchArn}}&maxResults={{MaxResults}}&nextToken={{NextToken}}&status={{Status}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListApiKeys_RequestParameters"></a>

The request uses the following URI parameters.

 ** [BranchArn](#API_ListApiKeys_RequestSyntax) **   <a name="amplifygen3-ListApiKeys-request-uri-BranchArn"></a>
The Amazon Resource Name (ARN) of the branch to list the API keys for.
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: Yes

 ** [MaxResults](#API_ListApiKeys_RequestSyntax) **   <a name="amplifygen3-ListApiKeys-request-uri-MaxResults"></a>
The maximum number of results to return in a single response.
Valid Range: Minimum value of 1. Maximum value of 50.

 ** [NextToken](#API_ListApiKeys_RequestSyntax) **   <a name="amplifygen3-ListApiKeys-request-uri-NextToken"></a>
The pagination token returned in a previous response, used to retrieve the next page of results.
Length Constraints: Minimum length of 1. Maximum length of 2000.

 ** [Status](#API_ListApiKeys_RequestSyntax) **   <a name="amplifygen3-ListApiKeys-request-uri-Status"></a>
The status to filter by. If you specify a status, the response includes only the keys that have that status. If you omit this, the response includes keys in every status.
Valid Values: `ACTIVE | INACTIVE`

## Request Body
<a name="API_ListApiKeys_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListApiKeys_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "ApiKeys": [
      {
         "ApiKeyId": "string",
         "CreatedAt": number,
         "Status": "string",
         "UpdatedAt": number
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_ListApiKeys_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [ApiKeys](#API_ListApiKeys_ResponseSyntax) **   <a name="amplifygen3-ListApiKeys-response-ApiKeys"></a>
The API keys for the branch. Each item includes the key's metadata, not its value.
Type: Array of [ApiKeySummary](API_ApiKeySummary.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

 ** [NextToken](#API_ListApiKeys_ResponseSyntax) **   <a name="amplifygen3-ListApiKeys-response-NextToken"></a>
The pagination token to use to retrieve the next page of results. This value is null when there are no more results to return.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2000.

## Errors
<a name="API_ListApiKeys_Errors"></a>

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
<a name="API_ListApiKeys_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/ListApiKeys)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/ListApiKeys)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ListApiKeys)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/ListApiKeys)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ListApiKeys)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/ListApiKeys)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/ListApiKeys)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/ListApiKeys)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/ListApiKeys)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ListApiKeys)
