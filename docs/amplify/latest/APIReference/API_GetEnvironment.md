---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetEnvironment.html
---

# GetEnvironment

Retrieves an environment for an Amplify Gen 3 app.

## Request Syntax
<a name="API_GetEnvironment_RequestSyntax"></a>

```
GET /apps/{{AppName}}/environments/{{EnvironmentName}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetEnvironment_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_GetEnvironment_RequestSyntax) **   <a name="amplifygen3-GetEnvironment-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [EnvironmentName](#API_GetEnvironment_RequestSyntax) **   <a name="amplifygen3-GetEnvironment-request-uri-EnvironmentName"></a>
The name of the environment.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_GetEnvironment_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetEnvironment_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "AppName": "string",
   "Backend": {
      "Auth": "string",
      "Database": {
         "BackupRetentionDays": number,
         "MaxBackendCapacityUnits": number
      },
      "DatabaseLogConfig": {
         "CloudWatchLogsConfig": {
            "LogGroupArn": "string",
            "SamplingRate": number,
            "Status": "string"
         },
         "S3Config": {
            "BucketArn": "string",
            "SamplingRate": number,
            "Status": "string"
         }
      }
   },
   "CreatedAt": number,
   "EnvironmentArn": "string",
   "EnvironmentName": "string",
   "EnvironmentRoleArn": "string",
   "EnvironmentRolePermissionMode": "string",
   "GradualRolloutConfig": { ... },
   "NetworkConfig": {
      "BuildNetworkConnectorArn": "string",
      "ComputeNetworkConnectorArn": "string"
   },
   "SourceConfig": { ... },
   "Type": "string",
   "UpdatedAt": number,
   "WafLogConfigs": [
      {
         "CloudWatchLogsConfig": {
            "LogGroupArn": "string",
            "SamplingRate": number,
            "Scope": "string",
            "Status": "string"
         },
         "S3Config": {
            "BucketArn": "string",
            "SamplingRate": number,
            "Scope": "string",
            "Status": "string"
         }
      }
   ],
   "Web": {
      "AccessLogConfig": {
         "CloudWatchLogsConfig": {
            "LogGroupArn": "string",
            "SamplingRate": number,
            "Status": "string"
         },
         "S3Config": {
            "BucketArn": "string",
            "SamplingRate": number,
            "Status": "string"
         }
      },
      "EnvironmentAliasConfig": {
         "RoutingMode": "string"
      },
      "SkewProtectionConfig": {
         "CookieMaxAgeSeconds": number,
         "Status": "string"
      }
   }
}
```

## Response Elements
<a name="API_GetEnvironment_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AppName](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.

 ** [Backend](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-Backend"></a>
The backend settings for the environment. Database is present only when the app has a backend. Auth is present whenever it is stored.
Type: [EnvironmentBackend](API_EnvironmentBackend.md) object

 ** [CreatedAt](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-CreatedAt"></a>
The time at which the environment was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [EnvironmentArn](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-EnvironmentArn"></a>
The Amazon Resource Name (ARN) of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

 ** [EnvironmentName](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-EnvironmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.

 ** [EnvironmentRoleArn](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-EnvironmentRoleArn"></a>
The Amazon Resource Name (ARN) of the IAM role for the environment.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.

 ** [EnvironmentRolePermissionMode](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-EnvironmentRolePermissionMode"></a>
The permission mode for the environment's IAM role.
Type: String
Valid Values: `SCOPED | FULL`

 ** [GradualRolloutConfig](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-GradualRolloutConfig"></a>
The gradual rollout settings.
Type: [GradualRolloutConfig](API_GradualRolloutConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [NetworkConfig](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-NetworkConfig"></a>
The VPC network configuration for the environment.
Type: [EnvironmentNetworkConfig](API_EnvironmentNetworkConfig.md) object

 ** [SourceConfig](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-SourceConfig"></a>
The source configuration for the environment.
Type: [EnvironmentSourceConfig](API_EnvironmentSourceConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [Type](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-Type"></a>
The type of the environment.
Type: String
Valid Values: `PRODUCTION | PREVIEW | CUSTOM`

 ** [UpdatedAt](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-UpdatedAt"></a>
The time at which the environment was last updated. The value is in ISO-8601 format.
Type: Timestamp

 ** [WafLogConfigs](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-WafLogConfigs"></a>
A list of the environment's AWS WAF log configurations. Omitted when the environment has no WAF log configuration.
Type: Array of [WafLogConfig](API_WafLogConfig.md) objects
Array Members: Fixed number of 1 item.

 ** [Web](#API_GetEnvironment_ResponseSyntax) **   <a name="amplifygen3-GetEnvironment-response-Web"></a>
The web hosting settings for the environment.
Type: [EnvironmentWebConfig](API_EnvironmentWebConfig.md) object

## Errors
<a name="API_GetEnvironment_Errors"></a>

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
<a name="API_GetEnvironment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetEnvironment)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetEnvironment)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetEnvironment)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetEnvironment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetEnvironment)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetEnvironment)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetEnvironment)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetEnvironment)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetEnvironment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetEnvironment)
