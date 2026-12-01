---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetBranch.html
---

# GetBranch

Returns information about a branch of an environment.

## Request Syntax
<a name="API_GetBranch_RequestSyntax"></a>

```
GET /apps/{{AppName}}/environments/{{EnvironmentName}}/branches/{{BranchName}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetBranch_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_GetBranch_RequestSyntax) **   <a name="amplifygen3-GetBranch-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [BranchName](#API_GetBranch_RequestSyntax) **   <a name="amplifygen3-GetBranch-request-uri-BranchName"></a>
The name of the branch.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: Yes

 ** [EnvironmentName](#API_GetBranch_RequestSyntax) **   <a name="amplifygen3-GetBranch-request-uri-EnvironmentName"></a>
The name of the environment.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_GetBranch_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetBranch_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "AppName": "string",
   "Backend": {
      "Auth": "string",
      "DatabaseConfig": {
         "BackupRetentionDays": number,
         "MaxBackendCapacityUnits": number
      },
      "DatabaseConnection": {
         "DatabaseName": "string",
         "Host": "string",
         "Port": number,
         "Username": "string"
      },
      "DatabaseUsage": {
         "Connections": number,
         "LastUsedAt": number,
         "MonthlyBackendCapacityUnitHours": number,
         "SampledAt": number,
         "StorageBytes": number
      },
      "Status": "string",
      "Url": "string"
   },
   "BranchArn": "string",
   "BranchName": "string",
   "CreatedAt": number,
   "EnvironmentName": "string",
   "GitBranchName": "string",
   "SourceBranch": {
      "BranchArn": "string",
      "BranchName": "string",
      "RestoreToTime": number
   }
}
```

## Response Elements
<a name="API_GetBranch_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AppName](#API_GetBranch_ResponseSyntax) **   <a name="amplifygen3-GetBranch-response-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.

 ** [Backend](#API_GetBranch_ResponseSyntax) **   <a name="amplifygen3-GetBranch-response-Backend"></a>
The backend of the branch. If Amplify can't read the state of the backend, the request fails.
Type: [BranchBackend](API_BranchBackend.md) object

 ** [BranchArn](#API_GetBranch_ResponseSyntax) **   <a name="amplifygen3-GetBranch-response-BranchArn"></a>
The Amazon Resource Name (ARN) of the branch.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?`

 ** [BranchName](#API_GetBranch_ResponseSyntax) **   <a name="amplifygen3-GetBranch-response-BranchName"></a>
The name of the branch.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z0-9]([a-z0-9-]*[a-z0-9])?`

 ** [CreatedAt](#API_GetBranch_ResponseSyntax) **   <a name="amplifygen3-GetBranch-response-CreatedAt"></a>
The time at which the branch was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [EnvironmentName](#API_GetBranch_ResponseSyntax) **   <a name="amplifygen3-GetBranch-response-EnvironmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.

 ** [GitBranchName](#API_GetBranch_ResponseSyntax) **   <a name="amplifygen3-GetBranch-response-GitBranchName"></a>
The name of the Git branch that the branch was created for. Present only for a branch that was created for a Git branch.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.

 ** [SourceBranch](#API_GetBranch_ResponseSyntax) **   <a name="amplifygen3-GetBranch-response-SourceBranch"></a>
The branch that this branch was restored from, and the point in time it was restored to. Present only for a branch that was created by RestoreBranch.
Type: [RestoreSourceBranch](API_RestoreSourceBranch.md) object

## Errors
<a name="API_GetBranch_Errors"></a>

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
<a name="API_GetBranch_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetBranch)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetBranch)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetBranch)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetBranch)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetBranch)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetBranch)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetBranch)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetBranch)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetBranch)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetBranch)
