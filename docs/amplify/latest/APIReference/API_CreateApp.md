---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_CreateApp.html
---

# CreateApp

Creates a new Amplify Gen 3 app.

## Request Syntax
<a name="API_CreateApp_RequestSyntax"></a>

```
POST /apps HTTP/1.1
Content-type: application/json

{
   "AppName": "{{string}}",
   "Backend": {
      "MigrationsDirectory": "{{string}}"
   },
   "DefaultEnvironmentsConfiguration": [
      {
         "Backend": {
            "Auth": "{{string}}",
            "Database": {
               "BackupRetentionDays": {{number}},
               "MaxBackendCapacityUnits": {{number}}
            }
         },
         "EnvironmentNetworkConfig": {
            "BuildNetworkConnectorArn": "{{string}}",
            "ComputeNetworkConnectorArn": "{{string}}"
         },
         "EnvironmentPermissionsConfig": {
            "ExecutionRoleArn": "{{string}}",
            "PermissionMode": "{{string}}"
         },
         "EnvironmentType": "{{string}}"
      }
   ],
   "SourceConfig": { ... },
   "Tags": {
      "{{string}}" : "{{string}}"
   },
   "Web": {
      "BuildConfig": {
         "BuildCommand": "{{string}}",
         "InstallCommand": "{{string}}",
         "OutputDirectory": "{{string}}",
         "RootDirectory": "{{string}}"
      }
   }
}
```

## URI Request Parameters
<a name="API_CreateApp_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateApp_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [AppName](#API_CreateApp_RequestSyntax) **   <a name="amplifygen3-CreateApp-request-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [Backend](#API_CreateApp_RequestSyntax) **   <a name="amplifygen3-CreateApp-request-Backend"></a>
The backend settings for the app. Omit this for a frontend-only app.
Type: [AppBackendRequest](API_AppBackendRequest.md) object
Required: No

 ** [DefaultEnvironmentsConfiguration](#API_CreateApp_RequestSyntax) **   <a name="amplifygen3-CreateApp-request-DefaultEnvironmentsConfiguration"></a>
The settings for the Production and Preview environments that Amplify creates for the app. Specify one entry for each environment.
Type: Array of [DefaultEnvironmentConfiguration](API_DefaultEnvironmentConfiguration.md) objects
Array Members: Fixed number of 2 items.
Required: Yes

 ** [SourceConfig](#API_CreateApp_RequestSyntax) **   <a name="amplifygen3-CreateApp-request-SourceConfig"></a>
The source repository configuration for the app.
Type: [AppSourceConfigRequest](API_AppSourceConfigRequest.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** [Tags](#API_CreateApp_RequestSyntax) **   <a name="amplifygen3-CreateApp-request-Tags"></a>
The tags to apply to the resource.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[a-zA-Z0-9 _\.:\/=+\-@]+`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[a-zA-Z0-9 _\.:\/=+\-@]*`
Required: No

 ** [Web](#API_CreateApp_RequestSyntax) **   <a name="amplifygen3-CreateApp-request-Web"></a>
The web hosting settings for the app.
Type: [AppWebConfigRequest](API_AppWebConfigRequest.md) object
Required: No

## Response Syntax
<a name="API_CreateApp_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "AppArn": "string"
}
```

## Response Elements
<a name="API_CreateApp_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AppArn](#API_CreateApp_ResponseSyntax) **   <a name="amplifygen3-CreateApp-response-AppArn"></a>
The Amazon Resource Name (ARN) of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

## Errors
<a name="API_CreateApp_Errors"></a>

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
<a name="API_CreateApp_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/CreateApp)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/CreateApp)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/CreateApp)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/CreateApp)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/CreateApp)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/CreateApp)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/CreateApp)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/CreateApp)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/CreateApp)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/CreateApp)
