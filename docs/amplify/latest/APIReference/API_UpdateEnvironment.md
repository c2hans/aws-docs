---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_UpdateEnvironment.html
---

# UpdateEnvironment

Updates an environment for an Amplify Gen 3 app.

## Request Syntax
<a name="API_UpdateEnvironment_RequestSyntax"></a>

```
PATCH /apps/{{AppName}}/environments/{{EnvironmentName}} HTTP/1.1
Content-type: application/json

{
   "Backend": {
      "Auth": "{{string}}",
      "Database": {
         "BackupRetentionDays": {{number}},
         "MaxBackendCapacityUnits": {{number}}
      },
      "DatabaseLogConfig": {
         "CloudWatchLogsConfig": {
            "SamplingRate": {{number}},
            "Status": "{{string}}"
         },
         "S3Config": {
            "BucketArn": "{{string}}",
            "SamplingRate": {{number}},
            "Status": "{{string}}"
         }
      }
   },
   "EnvironmentRoleArn": "{{string}}",
   "EnvironmentRolePermissionMode": "{{string}}",
   "GradualRolloutConfig": { ... },
   "NetworkConfig": {
      "BuildNetworkConnectorArn": "{{string}}",
      "ComputeNetworkConnectorArn": "{{string}}"
   },
   "SourceConfig": { ... },
   "WafLogConfigs": [
      {
         "CloudWatchLogsConfig": {
            "SamplingRate": {{number}},
            "Scope": "{{string}}",
            "Status": "{{string}}"
         },
         "S3Config": {
            "BucketArn": "{{string}}",
            "SamplingRate": {{number}},
            "Scope": "{{string}}",
            "Status": "{{string}}"
         }
      }
   ],
   "Web": {
      "AccessLogConfig": {
         "CloudWatchLogsConfig": {
            "SamplingRate": {{number}},
            "Status": "{{string}}"
         },
         "S3Config": {
            "BucketArn": "{{string}}",
            "SamplingRate": {{number}},
            "Status": "{{string}}"
         }
      },
      "EnvironmentAliasConfig": {
         "RoutingMode": "{{string}}"
      },
      "SkewProtectionConfig": {
         "CookieMaxAgeSeconds": {{number}},
         "Status": "{{string}}"
      }
   }
}
```

## URI Request Parameters
<a name="API_UpdateEnvironment_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [EnvironmentName](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-uri-EnvironmentName"></a>
The name of the environment.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_UpdateEnvironment_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [Backend](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-Backend"></a>
The backend settings for the environment. You can specify Auth and Database only when the app has a backend. An app without a backend can specify this only to turn off backend log delivery. If you omit a member, that setting is unchanged.
Type: [EnvironmentUpdateBackendRequest](API_EnvironmentUpdateBackendRequest.md) object
Required: No

 ** [EnvironmentRoleArn](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-EnvironmentRoleArn"></a>
The Amazon Resource Name (ARN) of the IAM role for the environment.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: No

 ** [EnvironmentRolePermissionMode](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-EnvironmentRolePermissionMode"></a>
The permission mode for the environment's IAM role.
Type: String
Valid Values: `SCOPED | FULL`
Required: No

 ** [GradualRolloutConfig](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-GradualRolloutConfig"></a>
The gradual rollout settings.
Type: [GradualRolloutConfig](API_GradualRolloutConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** [NetworkConfig](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-NetworkConfig"></a>
The VPC network configuration for the environment.
Type: [EnvironmentUpdateNetworkConfigRequest](API_EnvironmentUpdateNetworkConfigRequest.md) object
Required: No

 ** [SourceConfig](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-SourceConfig"></a>
The source configuration for the environment.
Type: [EnvironmentUpdateSourceConfigRequest](API_EnvironmentUpdateSourceConfigRequest.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** [WafLogConfigs](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-WafLogConfigs"></a>
A list of the environment's AWS WAF log configurations.
Type: Array of [WafLogConfigRequest](API_WafLogConfigRequest.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** [Web](#API_UpdateEnvironment_RequestSyntax) **   <a name="amplifygen3-UpdateEnvironment-request-Web"></a>
The web hosting settings for the environment.
Type: [EnvironmentUpdateWebConfigRequest](API_EnvironmentUpdateWebConfigRequest.md) object
Required: No

## Response Syntax
<a name="API_UpdateEnvironment_ResponseSyntax"></a>

```
HTTP/1.1 200
```

## Response Elements
<a name="API_UpdateEnvironment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_UpdateEnvironment_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource.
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

 ** ResourceNotFoundException **
The requested resource was not found.
 ** message **
A message that describes the error.
HTTP Status Code: 404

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
<a name="API_UpdateEnvironment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/UpdateEnvironment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/UpdateEnvironment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/UpdateEnvironment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/UpdateEnvironment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/UpdateEnvironment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/UpdateEnvironment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/UpdateEnvironment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/UpdateEnvironment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/UpdateEnvironment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/UpdateEnvironment)
