---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PutEvent.html
---

# PutEvent

Records a usage event for a user of an app. Usage events are the raw input that metrics aggregate.

## Request Syntax
<a name="API_PutEvent_RequestSyntax"></a>

```
POST /apps/{{appId}}/events?scope={{scope}} HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "eventType": "{{string}}",
   "properties": {
      "{{string}}" : "{{string}}"
   },
   "quantity": "{{string}}",
   "timestamp": {{number}},
   "userId": "{{string}}"
}
```

## URI Request Parameters
<a name="API_PutEvent_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_PutEvent_RequestSyntax) **   <a name="appmonetization-PutEvent-request-uri-appId"></a>
The ID of the app the event belongs to.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [scope](#API_PutEvent_RequestSyntax) **   <a name="appmonetization-PutEvent-request-uri-scope"></a>
The environment of the app that this operation applies to: the live app or the app's isolated sandbox test environment.
Valid Values: `sandbox | live`
Required: Yes

## Request Body
<a name="API_PutEvent_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_PutEvent_RequestSyntax) **   <a name="appmonetization-PutEvent-request-clientToken"></a>
A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[!-~]+`
Required: No

 ** [eventType](#API_PutEvent_RequestSyntax) **   <a name="appmonetization-PutEvent-request-eventType"></a>
The event type. Correlates with the event type of the metrics that aggregate it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z][a-z0-9_.]{0,63}`
Required: Yes

 ** [properties](#API_PutEvent_RequestSyntax) **   <a name="appmonetization-PutEvent-request-properties"></a>
The key/value properties carried on the event, usable in metric filters and grouping. When a metric sums or takes the max of a property, that property's value must be a plain non-negative decimal (up to 15 digits before the point and 6 after; no sign, exponent, spaces, or commas, for example "1200" or "12.5"), and events that break this are rejected.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 64.
Key Pattern: `[a-z][a-z0-9_.]*`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** [quantity](#API_PutEvent_RequestSyntax) **   <a name="appmonetization-PutEvent-request-quantity"></a>
The amount of usage the event represents, as a non-negative decimal string (for example, "1" or "12.5").
Type: String
Length Constraints: Minimum length of 1. Maximum length of 22.
Pattern: `(0|[1-9][0-9]{0,14})(\.[0-9]{1,6})?`
Required: Yes

 ** [timestamp](#API_PutEvent_RequestSyntax) **   <a name="appmonetization-PutEvent-request-timestamp"></a>
The time the event occurred.
Type: Timestamp
Required: Yes

 ** [userId](#API_PutEvent_RequestSyntax) **   <a name="appmonetization-PutEvent-request-userId"></a>
The ID of the end user the event is attributed to. Do not include personally identifiable or otherwise sensitive data in this value.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Za-z0-9_.~-]+`
Required: Yes

## Response Syntax
<a name="API_PutEvent_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "eventId": "string",
   "status": "string"
}
```

## Response Elements
<a name="API_PutEvent_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [eventId](#API_PutEvent_ResponseSyntax) **   <a name="appmonetization-PutEvent-response-eventId"></a>
The server-assigned identifier for the recorded event.
Type: String

 ** [status](#API_PutEvent_ResponseSyntax) **   <a name="appmonetization-PutEvent-response-status"></a>
The status of the recorded event.
Type: String

## Errors
<a name="API_PutEvent_Errors"></a>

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
<a name="API_PutEvent_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/PutEvent)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/PutEvent)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PutEvent)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/PutEvent)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PutEvent)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/PutEvent)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/PutEvent)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/PutEvent)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/PutEvent)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PutEvent)
