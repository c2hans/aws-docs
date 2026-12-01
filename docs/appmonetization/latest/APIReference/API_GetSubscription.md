---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_GetSubscription.html
---

# GetSubscription

Returns a user's current subscription and any pending change.

## Request Syntax
<a name="API_GetSubscription_RequestSyntax"></a>

```
GET /apps/{{appId}}/subscriptions/{{userId}}?scope={{scope}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetSubscription_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_GetSubscription_RequestSyntax) **   <a name="appmonetization-GetSubscription-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [scope](#API_GetSubscription_RequestSyntax) **   <a name="appmonetization-GetSubscription-request-uri-scope"></a>
Required. The environment: live or sandbox.
Valid Values: `sandbox | live`
Required: Yes

 ** [userId](#API_GetSubscription_RequestSyntax) **   <a name="appmonetization-GetSubscription-request-uri-userId"></a>
An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Za-z0-9_.~-]+`
Required: Yes

## Request Body
<a name="API_GetSubscription_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetSubscription_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "currentPeriodEndsAt": number,
   "pendingChange": {
      "effectiveAt": number,
      "planId": "string",
      "planName": "string"
   },
   "subscription": {
      "appId": "string",
      "billingAnchorDate": number,
      "billingCycle": "string",
      "effectiveAt": number,
      "planId": "string",
      "userId": "string"
   }
}
```

## Response Elements
<a name="API_GetSubscription_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [currentPeriodEndsAt](#API_GetSubscription_ResponseSyntax) **   <a name="appmonetization-GetSubscription-response-currentPeriodEndsAt"></a>
The time when the current billing period ends and the next begins. Pending changes take effect and usage quotas reset at this time. Null for one-time subscriptions.
Type: Timestamp

 ** [pendingChange](#API_GetSubscription_ResponseSyntax) **   <a name="appmonetization-GetSubscription-response-pendingChange"></a>
The scheduled change to the subscription, if one is pending; null otherwise.
Type: [PendingChange](API_PendingChange.md) object

 ** [subscription](#API_GetSubscription_ResponseSyntax) **   <a name="appmonetization-GetSubscription-response-subscription"></a>
The user's current subscription.
Type: [Subscription](API_Subscription.md) object

## Errors
<a name="API_GetSubscription_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller does not have sufficient permission to perform this action.
 ** message **
Human-readable description of the access-denied condition.
HTTP Status Code: 403

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** message **
Human-readable description of the server error.
 ** retryAfterSeconds **
Advice to clients on when the call can be safely retried.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The referenced resource does not exist.
 ** message **
Human-readable description of the missing resource.
 ** resourceId **
Identifier of the resource that was not found.
 ** resourceType **
Type of the resource that was not found (for example, "App" or "Plan").
HTTP Status Code: 404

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
<a name="API_GetSubscription_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/GetSubscription)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/GetSubscription)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/GetSubscription)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/GetSubscription)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/GetSubscription)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/GetSubscription)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/GetSubscription)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/GetSubscription)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/GetSubscription)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/GetSubscription)
