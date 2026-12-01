---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AcceptForkPullRequestDeployment.html
---

# AcceptForkPullRequestDeployment

Accepts a deployment for a specific commit from a forked-repository pull request. Each commit must be accepted before it can be deployed to a preview environment.

## Request Syntax
<a name="API_AcceptForkPullRequestDeployment_RequestSyntax"></a>

```
POST /apps/{{AppName}}/fork-pr-authorizations HTTP/1.1
Content-type: application/json

{
   "CommitSha": "{{string}}",
   "EnvironmentName": "{{string}}",
   "PullRequestNumber": "{{string}}"
}
```

## URI Request Parameters
<a name="API_AcceptForkPullRequestDeployment_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_AcceptForkPullRequestDeployment_RequestSyntax) **   <a name="amplifygen3-AcceptForkPullRequestDeployment-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_AcceptForkPullRequestDeployment_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [CommitSha](#API_AcceptForkPullRequestDeployment_RequestSyntax) **   <a name="amplifygen3-AcceptForkPullRequestDeployment-request-CommitSha"></a>
The full commit SHA in the forked-repository pull request to accept.
Type: String
Length Constraints: Fixed length of 40.
Pattern: `[0-9a-f]{40}`
Required: Yes

 ** [EnvironmentName](#API_AcceptForkPullRequestDeployment_RequestSyntax) **   <a name="amplifygen3-AcceptForkPullRequestDeployment-request-EnvironmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [PullRequestNumber](#API_AcceptForkPullRequestDeployment_RequestSyntax) **   <a name="amplifygen3-AcceptForkPullRequestDeployment-request-PullRequestNumber"></a>
The number of the forked-repository pull request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 16.
Pattern: `[0-9]+`
Required: No

## Response Syntax
<a name="API_AcceptForkPullRequestDeployment_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Outcome": "string"
}
```

## Response Elements
<a name="API_AcceptForkPullRequestDeployment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Outcome](#API_AcceptForkPullRequestDeployment_ResponseSyntax) **   <a name="amplifygen3-AcceptForkPullRequestDeployment-response-Outcome"></a>
The outcome of the request. Indicates whether the commit was newly accepted or had already been accepted.
Type: String
Valid Values: `ACCEPTED | ALREADY_ACCEPTED`

## Errors
<a name="API_AcceptForkPullRequestDeployment_Errors"></a>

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
<a name="API_AcceptForkPullRequestDeployment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AcceptForkPullRequestDeployment)
