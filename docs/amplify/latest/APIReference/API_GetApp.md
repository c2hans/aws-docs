---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetApp.html
---

# GetApp

Retrieves an Amplify Gen 3 app.

## Request Syntax
<a name="API_GetApp_RequestSyntax"></a>

```
GET /apps/{{AppName}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetApp_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_GetApp_RequestSyntax) **   <a name="amplifygen3-GetApp-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_GetApp_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetApp_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "AppArn": "string",
   "AppName": "string",
   "Backend": {
      "DatabaseUsage": {
         "LastUsedAt": number,
         "MonthlyBackendCapacityUnitHours": number
      },
      "MigrationsDirectory": "string",
      "Status": "string"
   },
   "CreatedAt": number,
   "SourceConfig": { ... },
   "UpdatedAt": number,
   "WafConfigs": [
      {
         "StatusReason": "string",
         "StatusReasonCode": "string",
         "WafStatus": "string",
         "WebAclArn": "string"
      }
   ],
   "Web": {
      "BuildConfig": {
         "BuildCommand": "string",
         "InstallCommand": "string",
         "OutputDirectory": "string",
         "RootDirectory": "string"
      }
   }
}
```

## Response Elements
<a name="API_GetApp_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AppArn](#API_GetApp_ResponseSyntax) **   <a name="amplifygen3-GetApp-response-AppArn"></a>
The Amazon Resource Name (ARN) of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

 ** [AppName](#API_GetApp_ResponseSyntax) **   <a name="amplifygen3-GetApp-response-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.

 ** [Backend](#API_GetApp_ResponseSyntax) **   <a name="amplifygen3-GetApp-response-Backend"></a>
The backend settings for the app. Present only when the app has a backend.
Type: [AppBackend](API_AppBackend.md) object

 ** [CreatedAt](#API_GetApp_ResponseSyntax) **   <a name="amplifygen3-GetApp-response-CreatedAt"></a>
The time at which the app was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [SourceConfig](#API_GetApp_ResponseSyntax) **   <a name="amplifygen3-GetApp-response-SourceConfig"></a>
The source configuration for the app.
Type: [AppSourceConfig](API_AppSourceConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [UpdatedAt](#API_GetApp_ResponseSyntax) **   <a name="amplifygen3-GetApp-response-UpdatedAt"></a>
The time at which the app was last updated. The value is in ISO-8601 format.
Type: Timestamp

 ** [WafConfigs](#API_GetApp_ResponseSyntax) **   <a name="amplifygen3-GetApp-response-WafConfigs"></a>
A list of the app's AWS WAF configurations. Omitted when the app has no web ACL association.
Type: Array of [WafConfig](API_WafConfig.md) objects
Array Members: Fixed number of 1 item.

 ** [Web](#API_GetApp_ResponseSyntax) **   <a name="amplifygen3-GetApp-response-Web"></a>
The web hosting settings for the app.
Type: [AppWebConfig](API_AppWebConfig.md) object

## Errors
<a name="API_GetApp_Errors"></a>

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

## See Also
<a name="API_GetApp_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetApp)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetApp)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetApp)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetApp)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetApp)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetApp)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetApp)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetApp)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetApp)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetApp)
