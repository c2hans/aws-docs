---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_ListGitBranches.html
---

# ListGitBranches

Lists the branches of a repository. The AWS Management Console uses this operation to show the branches that you can choose from when you create an app.

## Request Syntax
<a name="API_ListGitBranches_RequestSyntax"></a>

```
GET /git-connections/git-branches?maxResults={{MaxResults}}&nextToken={{NextToken}}&owner={{Owner}}&provider={{Provider}}&repositoryName={{RepositoryName}}&repositoryPath={{RepositoryPath}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListGitBranches_RequestParameters"></a>

The request uses the following URI parameters.

 ** [MaxResults](#API_ListGitBranches_RequestSyntax) **   <a name="amplifygen3-ListGitBranches-request-uri-MaxResults"></a>
The maximum number of results to return in a single response.
Valid Range: Minimum value of 1. Maximum value of 50.

 ** [NextToken](#API_ListGitBranches_RequestSyntax) **   <a name="amplifygen3-ListGitBranches-request-uri-NextToken"></a>
The pagination token returned in a previous response, used to retrieve the next page of results.
Length Constraints: Minimum length of 1. Maximum length of 2000.

 ** [Owner](#API_ListGitBranches_RequestSyntax) **   <a name="amplifygen3-ListGitBranches-request-uri-Owner"></a>
The account that the Git connection is for. The value depends on the provider:
+ For GitHub, specify the user or organization name.
+ For GitLab, specify the user name.
To get this value, call ListGitConnections.
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

 ** [Provider](#API_ListGitBranches_RequestSyntax) **   <a name="amplifygen3-ListGitBranches-request-uri-Provider"></a>
The Git provider.
Valid Values: `GITHUB | GITLAB`
Required: Yes

 ** [RepositoryName](#API_ListGitBranches_RequestSyntax) **   <a name="amplifygen3-ListGitBranches-request-uri-RepositoryName"></a>
The name of the repository, which is the last segment of RepositoryPath.
Length Constraints: Minimum length of 1. Maximum length of 255.

 ** [RepositoryPath](#API_ListGitBranches_RequestSyntax) **   <a name="amplifygen3-ListGitBranches-request-uri-RepositoryPath"></a>
The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. To get this value, call ListRepositories.
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

## Request Body
<a name="API_ListGitBranches_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListGitBranches_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Branches": [
      {
         "Name": "string"
      }
   ],
   "NextToken": "string"
}
```

## Response Elements
<a name="API_ListGitBranches_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Branches](#API_ListGitBranches_ResponseSyntax) **   <a name="amplifygen3-ListGitBranches-response-Branches"></a>
The branches of the repository.
Type: Array of [GitBranchSummary](API_GitBranchSummary.md) objects

 ** [NextToken](#API_ListGitBranches_ResponseSyntax) **   <a name="amplifygen3-ListGitBranches-response-NextToken"></a>
The token to use in the next request to get the next page of results. This value is absent when there are no more results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2000.

## Errors
<a name="API_ListGitBranches_Errors"></a>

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
<a name="API_ListGitBranches_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/ListGitBranches)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/ListGitBranches)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/ListGitBranches)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/ListGitBranches)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/ListGitBranches)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/ListGitBranches)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/ListGitBranches)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/ListGitBranches)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/ListGitBranches)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/ListGitBranches)
