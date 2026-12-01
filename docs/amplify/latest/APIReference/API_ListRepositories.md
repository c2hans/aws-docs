---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ListRepositories.html
---

# ListRepositories

Lists the repositories that a Git connection can access. For GitHub, these are the repositories that you granted to the app installation. For GitLab, these are the projects that you're a member of, with the most recently active first. The AWS Management Console uses this operation to show the repositories that you can choose from when you create an app.

## Request Syntax
<a name="API_ListRepositories_RequestSyntax"></a>

```
GET /git-connections/repositories?maxResults={{MaxResults}}&nextToken={{NextToken}}&owner={{Owner}}&provider={{Provider}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListRepositories_RequestParameters"></a>

The request uses the following URI parameters.

 ** [MaxResults](#API_ListRepositories_RequestSyntax) **   <a name="amplifygen3-ListRepositories-request-uri-MaxResults"></a>
The maximum number of results to return in a single response.
Valid Range: Minimum value of 1. Maximum value of 50.

 ** [NextToken](#API_ListRepositories_RequestSyntax) **   <a name="amplifygen3-ListRepositories-request-uri-NextToken"></a>
The pagination token returned in a previous response, used to retrieve the next page of results.
Length Constraints: Minimum length of 1. Maximum length of 2000.

 ** [Owner](#API_ListRepositories_RequestSyntax) **   <a name="amplifygen3-ListRepositories-request-uri-Owner"></a>
The account that the Git connection is for. The value depends on the provider:
+ For GitHub, specify the user or organization name.
+ For GitLab, specify the user name.
To get this value, call ListGitConnections.
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

 ** [Provider](#API_ListRepositories_RequestSyntax) **   <a name="amplifygen3-ListRepositories-request-uri-Provider"></a>
The Git provider.
Valid Values: `GITHUB | GITLAB`
Required: Yes

## Request Body
<a name="API_ListRepositories_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListRepositories_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "NextToken": "string",
   "Repositories": [
      {
         "CloneUrl": "string",
         "DefaultBranch": "string",
         "Name": "string",
         "Owner": "string",
         "Provider": "string",
         "RepositoryPath": "string",
         "UpdatedAt": number
      }
   ]
}
```

## Response Elements
<a name="API_ListRepositories_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NextToken](#API_ListRepositories_ResponseSyntax) **   <a name="amplifygen3-ListRepositories-response-NextToken"></a>
The token to use in the next request to get the next page of results. This value is absent when there are no more results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2000.

 ** [Repositories](#API_ListRepositories_ResponseSyntax) **   <a name="amplifygen3-ListRepositories-response-Repositories"></a>
The repositories that the connection can access.
Type: Array of [RepositorySummary](API_RepositorySummary.md) objects

## Errors
<a name="API_ListRepositories_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** GitConnectionDisconnectedException **
The Git connection doesn't exist, or the Git provider no longer accepts its access. For example, the app was uninstalled or access was revoked. Reconnect the Git provider account, and then try again.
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
<a name="API_ListRepositories_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/ListRepositories)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/ListRepositories)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ListRepositories)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/ListRepositories)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ListRepositories)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/ListRepositories)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/ListRepositories)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/ListRepositories)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/ListRepositories)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ListRepositories)
