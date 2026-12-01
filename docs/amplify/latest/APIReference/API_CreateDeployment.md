---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_CreateDeployment.html
---

# CreateDeployment

Creates a deployment for an environment of an Amplify Gen 3 app.

## Request Syntax
<a name="API_CreateDeployment_RequestSyntax"></a>

```
POST /apps/{{AppName}}/environments/{{EnvironmentName}}/deployments HTTP/1.1
Content-type: application/json

{
   "BranchArn": "{{string}}",
   "Description": "{{string}}",
   "PublishableKeyAction": "{{string}}",
   "SourceConfig": { ... },
   "Tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_CreateDeployment_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_CreateDeployment_RequestSyntax) **   <a name="amplifygen3-CreateDeployment-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [EnvironmentName](#API_CreateDeployment_RequestSyntax) **   <a name="amplifygen3-CreateDeployment-request-uri-EnvironmentName"></a>
The name of the environment.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_CreateDeployment_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [BranchArn](#API_CreateDeployment_RequestSyntax) **   <a name="amplifygen3-CreateDeployment-request-BranchArn"></a>
The Amazon Resource Name (ARN) of the branch to deploy to. This applies only to an app with a backend. The branch must belong to the same app and environment. In the Production environment, it must be the production branch. If you omit this, Amplify chooses the branch and creates it if it doesn't exist.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: No

 ** [Description](#API_CreateDeployment_RequestSyntax) **   <a name="amplifygen3-CreateDeployment-request-Description"></a>
The description of the deployment.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** [PublishableKeyAction](#API_CreateDeployment_RequestSyntax) **   <a name="amplifygen3-CreateDeployment-request-PublishableKeyAction"></a>
Specifies what the deployment does with the branch's publishable key, for an app with a backend. CREATE\_NEW creates a new key that this deployment and later deployments use. The previous key stays active until you revoke it with RevokeApiKey. REUSE, the default, uses the branch's current key.
Type: String
Valid Values: `REUSE | CREATE_NEW`
Required: No

 ** [SourceConfig](#API_CreateDeployment_RequestSyntax) **   <a name="amplifygen3-CreateDeployment-request-SourceConfig"></a>
The source to deploy.
Type: [DeploymentSourceConfigRequest](API_DeploymentSourceConfigRequest.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** [Tags](#API_CreateDeployment_RequestSyntax) **   <a name="amplifygen3-CreateDeployment-request-Tags"></a>
The tags to apply to the resource.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[a-zA-Z0-9 _\.:\/=+\-@]+`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[a-zA-Z0-9 _\.:\/=+\-@]*`
Required: No

## Response Syntax
<a name="API_CreateDeployment_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "DeploymentArn": "string",
   "DeploymentId": "string",
   "Status": "string"
}
```

## Response Elements
<a name="API_CreateDeployment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [DeploymentArn](#API_CreateDeployment_ResponseSyntax) **   <a name="amplifygen3-CreateDeployment-response-DeploymentArn"></a>
The Amazon Resource Name (ARN) of the deployment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

 ** [DeploymentId](#API_CreateDeployment_ResponseSyntax) **   <a name="amplifygen3-CreateDeployment-response-DeploymentId"></a>
The ID of the deployment.
Type: String
Length Constraints: Fixed length of 10.
Pattern: `[a-z0-9]{10}`

 ** [Status](#API_CreateDeployment_ResponseSyntax) **   <a name="amplifygen3-CreateDeployment-response-Status"></a>
The status of the deployment.
Type: String
Valid Values: `QUEUED | IN_PROGRESS | SUCCEEDED | FAILED | EXPIRED | CANCELLED`

## Errors
<a name="API_CreateDeployment_Errors"></a>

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

 ** RoleNotAssumableException **
The specified IAM role cannot be assumed. Verify the role and its trust policy, and try again.
 ** message **
A message that describes the error.
HTTP Status Code: 409

 ** ServiceQuotaExceededException **
The request would exceed a service quota for your account.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the service quota that was exceeded.
 ** serviceCode **
The code of the service that the quota belongs to.
HTTP Status Code: 402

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
<a name="API_CreateDeployment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/CreateDeployment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/CreateDeployment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/CreateDeployment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/CreateDeployment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/CreateDeployment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/CreateDeployment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/CreateDeployment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/CreateDeployment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/CreateDeployment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/CreateDeployment)
