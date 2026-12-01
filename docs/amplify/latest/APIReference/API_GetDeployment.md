---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetDeployment.html
---

# GetDeployment

Retrieves a deployment for an environment of an Amplify Gen 3 app.

## Request Syntax
<a name="API_GetDeployment_RequestSyntax"></a>

```
GET /apps/{{AppName}}/environments/{{EnvironmentName}}/deployments/{{DeploymentId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetDeployment_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_GetDeployment_RequestSyntax) **   <a name="amplifygen3-GetDeployment-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [DeploymentId](#API_GetDeployment_RequestSyntax) **   <a name="amplifygen3-GetDeployment-request-uri-DeploymentId"></a>
The ID of the deployment.
Length Constraints: Fixed length of 10.
Pattern: `[a-z0-9]{10}`
Required: Yes

 ** [EnvironmentName](#API_GetDeployment_RequestSyntax) **   <a name="amplifygen3-GetDeployment-request-uri-EnvironmentName"></a>
The name of the environment.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_GetDeployment_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetDeployment_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "Aliases": [
      {
         "AliasArn": "string",
         "AliasName": "string",
         "CreatedAt": number,
         "RoutingConfig": [
            {
               "DeploymentId": "string",
               "Weight": number
            }
         ],
         "Type": "string",
         "UpdatedAt": number,
         "Url": "string"
      }
   ],
   "AppName": "string",
   "Backend": {
      "Auth": "string",
      "Database": {
         "BackupRetentionDays": number,
         "MaxBackendCapacityUnits": number
      },
      "MigrationsDirectory": "string"
   },
   "Branch": {
      "Backend": {
         "PublishableKeyId": "string",
         "Url": "string"
      },
      "BranchArn": "string",
      "BranchName": "string"
   },
   "CreatedAt": number,
   "DeploymentArn": "string",
   "DeploymentId": "string",
   "Description": "string",
   "DomainName": "string",
   "EndedAt": number,
   "EnvironmentName": "string",
   "EnvironmentVariables": [
      {
         "Comment": "string",
         "Key": "string",
         "Scope": "string",
         "SourceIntegrationArn": "string",
         "Type": "string",
         "Value": "string"
      }
   ],
   "ExpiredAt": number,
   "SessionPolicy": "string",
   "SourceConfig": { ... },
   "StartedAt": number,
   "Status": "string",
   "StatusReason": "string",
   "StatusReasonCode": "string",
   "Steps": {
      "Build": {
         "EndedAt": number,
         "StartedAt": number,
         "Status": "string"
      },
      "Deploy": {
         "EndedAt": number,
         "StartedAt": number,
         "Status": "string"
      },
      "Migration": {
         "AppliedMigrationNames": [ "string" ],
         "EndedAt": number,
         "SkippedMigrationNames": [ "string" ],
         "StartedAt": number,
         "Status": "string"
      }
   }
}
```

## Response Elements
<a name="API_GetDeployment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Aliases](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-Aliases"></a>
The aliases.
Type: Array of [AliasSummary](API_AliasSummary.md) objects

 ** [AppName](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.

 ** [Backend](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-Backend"></a>
The backend settings that the deployment captured when it was created. Present only when the app has a backend.
Type: [DeploymentBackend](API_DeploymentBackend.md) object

 ** [Branch](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-Branch"></a>
The branch that the deployment ran against. Present after the deployment's branch exists.
Type: [DeploymentBranch](API_DeploymentBranch.md) object

 ** [CreatedAt](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-CreatedAt"></a>
The time at which the deployment was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [DeploymentArn](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-DeploymentArn"></a>
The Amazon Resource Name (ARN) of the deployment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

 ** [DeploymentId](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-DeploymentId"></a>
The ID of the deployment.
Type: String
Length Constraints: Fixed length of 10.
Pattern: `[a-z0-9]{10}`

 ** [Description](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-Description"></a>
The description of the deployment.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [DomainName](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-DomainName"></a>
The fully qualified domain name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.

 ** [EndedAt](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-EndedAt"></a>
The time at which processing ended. The value is in ISO-8601 format.
Type: Timestamp

 ** [EnvironmentName](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-EnvironmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.

 ** [EnvironmentVariables](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-EnvironmentVariables"></a>
The environment variables.
Type: Array of [EnvironmentVariableOutput](API_EnvironmentVariableOutput.md) objects

 ** [ExpiredAt](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-ExpiredAt"></a>
The time at which the deployment expired. The value is in ISO-8601 format.
Type: Timestamp

 ** [SessionPolicy](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-SessionPolicy"></a>
The IAM session policy, as a JSON document, that the app's runtime was scoped to for this deployment.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 2048.

 ** [SourceConfig](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-SourceConfig"></a>
The source configuration for the deployment.
Type: [DeploymentSourceConfig](API_DeploymentSourceConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [StartedAt](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-StartedAt"></a>
The time at which processing started. The value is in ISO-8601 format.
Type: Timestamp

 ** [Status](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-Status"></a>
The status of the deployment.
Type: String
Valid Values: `QUEUED | IN_PROGRESS | SUCCEEDED | FAILED | EXPIRED | CANCELLED`

 ** [StatusReason](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-StatusReason"></a>
The reason for the status.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1000.

 ** [StatusReasonCode](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-StatusReasonCode"></a>
A code that identifies the reason for the status.
Type: String
Valid Values: `INTERNAL_SERVICE_ERROR | BUILD_FAILED | BUILD_TIMEOUT | OUTPUT_DIRECTORY_NOT_FOUND | GIT_CLONE_FAILED | SOURCE_DOWNLOAD_FAILED | CONFIG_RETRIEVAL_FAILED | BINDING_RESOLUTION_FAILED | RESOURCE_DELETED | COLLAPSED | AT_ACCOUNT_CONCURRENCY_LIMIT | OTHER_DEPLOYMENT_IN_PROGRESS | MIGRATION_FAILED | BRANCH_LIMIT_EXCEEDED | PUBLISHABLE_KEY_LIMIT_EXCEEDED | ROLE_NOT_ASSUMABLE`

 ** [Steps](#API_GetDeployment_ResponseSyntax) **   <a name="amplifygen3-GetDeployment-response-Steps"></a>
The steps of the deployment. Each step that applies to the deployment is present from the time that the deployment is created.
Type: [DeploymentSteps](API_DeploymentSteps.md) object

## Errors
<a name="API_GetDeployment_Errors"></a>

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
<a name="API_GetDeployment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetDeployment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetDeployment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetDeployment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetDeployment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetDeployment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetDeployment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetDeployment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetDeployment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetDeployment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetDeployment)
