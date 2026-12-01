---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_CreateApp.html
---

# CreateApp

Creates an app. AWS App Monetization assigns a unique app identifier. This operation is idempotent: a repeated request with the same clientToken returns the app created by the original request.

## Request Syntax
<a name="API_CreateApp_RequestSyntax"></a>

```
POST /apps HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "costTracking": {
      "roleArn": "{{string}}"
   },
   "description": "{{string}}",
   "name": "{{string}}",
   "tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_CreateApp_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateApp_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_CreateApp_RequestSyntax) **   <a name="appmonetization-CreateApp-request-clientToken"></a>
A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[!-~]+`
Required: No

 ** [costTracking](#API_CreateApp_RequestSyntax) **   <a name="appmonetization-CreateApp-request-costTracking"></a>
Optional cost-tracking configuration: the IAM role AWS App Monetization uses to track this app's AWS costs. To pass a role, you must have permission for iam:PassRole on it.
Type: [CostTrackingConfiguration](API_CostTrackingConfiguration.md) object
Required: No

 ** [description](#API_CreateApp_RequestSyntax) **   <a name="appmonetization-CreateApp-request-description"></a>
A longer description of what the app does.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `([^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?)?`
Required: No

 ** [name](#API_CreateApp_RequestSyntax) **   <a name="appmonetization-CreateApp-request-name"></a>
A human-readable display name for the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: Yes

 ** [tags](#API_CreateApp_RequestSyntax) **   <a name="appmonetization-CreateApp-request-tags"></a>
Optional tags to add to the app when it is created. To add tags when you create the app, you must also have permission for appmonetization:TagResource.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

## Response Syntax
<a name="API_CreateApp_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "app": {
      "appId": "string",
      "arn": "string",
      "createdAt": number,
      "description": "string",
      "name": "string",
      "status": "string"
   }
}
```

## Response Elements
<a name="API_CreateApp_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [app](#API_CreateApp_ResponseSyntax) **   <a name="appmonetization-CreateApp-response-app"></a>
The created app, carrying its service-assigned appId and initial status. On an idempotent replay with the same clientToken, this is the app the original call created.
Type: [App](API_App.md) object

## Errors
<a name="API_CreateApp_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller does not have sufficient permission to perform this action.
 ** message **
Human-readable description of the access-denied condition.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
 ** message **
Human-readable description of the conflict.
 ** resourceId **
Identifier of the resource in a conflicting state.
 ** resourceType **
Type of the resource in a conflicting state.
HTTP Status Code: 409

 ** IdempotencyConflictException **
The clientToken was reused with a request that differs from the original request. Retry the operation with a new clientToken.
 ** message **
Human-readable description of the token conflict. Names clientToken as the field at fault.
HTTP Status Code: 409

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** message **
Human-readable description of the server error.
 ** retryAfterSeconds **
Advice to clients on when the call can be safely retried.
HTTP Status Code: 500

 ** ServiceQuotaExceededException **
The request would cause a service quota to be exceeded.
 ** message **
Human-readable description of the exceeded quota.
 ** quotaCode **
Service Quotas identifier for the exceeded quota.
 ** resourceId **
Identifier of the resource affected.
 ** resourceType **
Type of the resource affected.
 ** serviceCode **
Service Quotas identifier for the originating service.
HTTP Status Code: 402

 ** ThrottlingException **
The request was denied due to request throttling.
 ** message **
Human-readable description of the throttling condition.
 ** quotaCode **
Service Quotas identifier for the throttled quota.
 ** retryAfterSeconds **
Advice to clients on when the call can be safely retried.
 ** serviceCode **
Service Quotas identifier for the originating service.
HTTP Status Code: 429

 ** ValidationException **
The request failed input validation.
 ** fieldList **
The specific input fields that failed validation, when applicable.
 ** message **
Human-readable description of what failed validation.
 ** reason **
Machine-readable reason the request failed validation, so callers act without parsing the message.
HTTP Status Code: 400

## See Also
<a name="API_CreateApp_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/CreateApp)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/CreateApp)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/CreateApp)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/CreateApp)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/CreateApp)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/CreateApp)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/CreateApp)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/CreateApp)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/CreateApp)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/CreateApp)
