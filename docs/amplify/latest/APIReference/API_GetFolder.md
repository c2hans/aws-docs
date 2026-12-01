---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetFolder.html
---

# GetFolder

Lists the files and subfolders directly inside a folder of a repository branch. The AWS Management Console uses this operation when you create an app from a repository. To browse a repository in detail, use your Git provider.

## Request Syntax
<a name="API_GetFolder_RequestSyntax"></a>

```
GET /git-connections/folder?branch={{Branch}}&folderPath={{FolderPath}}&owner={{Owner}}&provider={{Provider}}&repositoryName={{RepositoryName}}&repositoryPath={{RepositoryPath}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetFolder_RequestParameters"></a>

The request uses the following URI parameters.

 ** [Branch](#API_GetFolder_RequestSyntax) **   <a name="amplifygen3-GetFolder-request-uri-Branch"></a>
The name of the branch to read from.
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** [FolderPath](#API_GetFolder_RequestSyntax) **   <a name="amplifygen3-GetFolder-request-uri-FolderPath"></a>
The path of the folder, relative to the root of the repository, for example src/app. To list the root of the repository, use /.
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: Yes

 ** [Owner](#API_GetFolder_RequestSyntax) **   <a name="amplifygen3-GetFolder-request-uri-Owner"></a>
The account that the Git connection is for. The value depends on the provider:
+ For GitHub, specify the user or organization name.
+ For GitLab, specify the user name.
To get this value, call ListGitConnections.
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

 ** [Provider](#API_GetFolder_RequestSyntax) **   <a name="amplifygen3-GetFolder-request-uri-Provider"></a>
The Git provider.
Valid Values: `GITHUB | GITLAB`
Required: Yes

 ** [RepositoryName](#API_GetFolder_RequestSyntax) **   <a name="amplifygen3-GetFolder-request-uri-RepositoryName"></a>
The name of the repository, which is the last segment of RepositoryPath.
Length Constraints: Minimum length of 1. Maximum length of 255.

 ** [RepositoryPath](#API_GetFolder_RequestSyntax) **   <a name="amplifygen3-GetFolder-request-uri-RepositoryPath"></a>
The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. To get this value, call ListRepositories.
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

## Request Body
<a name="API_GetFolder_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetFolder_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Files": [
      {
         "AbsolutePath": "string",
         "RelativePath": "string"
      }
   ],
   "FolderPath": "string",
   "SubFolders": [
      {
         "AbsolutePath": "string",
         "RelativePath": "string"
      }
   ]
}
```

## Response Elements
<a name="API_GetFolder_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Files](#API_GetFolder_ResponseSyntax) **   <a name="amplifygen3-GetFolder-response-Files"></a>
The files directly inside the folder.
Type: Array of [FileReference](API_FileReference.md) objects

 ** [FolderPath](#API_GetFolder_ResponseSyntax) **   <a name="amplifygen3-GetFolder-response-FolderPath"></a>
The path of the folder that was listed.
Type: String

 ** [SubFolders](#API_GetFolder_ResponseSyntax) **   <a name="amplifygen3-GetFolder-response-SubFolders"></a>
The folders directly inside the folder.
Type: Array of [FolderReference](API_FolderReference.md) objects

## Errors
<a name="API_GetFolder_Errors"></a>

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
<a name="API_GetFolder_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetFolder)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetFolder)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetFolder)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetFolder)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetFolder)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetFolder)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetFolder)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetFolder)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetFolder)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetFolder)
