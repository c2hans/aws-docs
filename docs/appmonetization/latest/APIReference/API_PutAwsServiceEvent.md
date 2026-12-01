---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PutAwsServiceEvent.html
---

# PutAwsServiceEvent

Records an AWS service usage event for cost attribution. The event is accepted and processed asynchronously.

## Request Syntax
<a name="API_PutAwsServiceEvent_RequestSyntax"></a>

```
POST /apps/{{appId}}/service-events?scope={{scope}} HTTP/1.1
Content-type: application/json

{
   "awsRegion": "{{string}}",
   "clientToken": "{{string}}",
   "operation": "{{string}}",
   "properties": {
      "{{string}}" : "{{string}}"
   },
   "quantity": "{{string}}",
   "service": "{{string}}",
   "timestamp": {{number}},
   "userId": "{{string}}"
}
```

## URI Request Parameters
<a name="API_PutAwsServiceEvent_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [scope](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-uri-scope"></a>
The environment of the app that this operation applies to. Specify live to use the live app, or sandbox to use the app's isolated test environment.
Valid Values: `sandbox | live`
Required: Yes

## Request Body
<a name="API_PutAwsServiceEvent_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [awsRegion](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-awsRegion"></a>
The AWS Region in which the event occurred.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z][a-z0-9-]*`
Required: No

 ** [clientToken](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-clientToken"></a>
A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[!-~]+`
Required: No

 ** [operation](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-operation"></a>
The AWS operation (API action) that produced the usage event.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9]+`
Required: Yes

 ** [properties](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-properties"></a>
The key/value properties carried on a usage event. Property values can be referenced by metric filters and grouping.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 64.
Key Pattern: `[a-z][a-z0-9_.]*`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** [quantity](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-quantity"></a>
A non-negative decimal quantity represented as a string (for example, "1500" or "12.5").
Type: String
Length Constraints: Minimum length of 1. Maximum length of 22.
Pattern: `(0|[1-9][0-9]{0,14})(\.[0-9]{1,6})?`
Required: No

 ** [service](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-service"></a>
The AWS service name that emitted the usage event.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9-]+( [a-zA-Z0-9-]+)*`
Required: Yes

 ** [timestamp](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-timestamp"></a>
The time the event occurred, as an ISO-8601 date-time in UTC (for example, "2026-07-26T15:04:05Z").
Type: Timestamp
Required: Yes

 ** [userId](#API_PutAwsServiceEvent_RequestSyntax) **   <a name="appmonetization-PutAwsServiceEvent-request-userId"></a>
An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Za-z0-9_.~-]+`
Required: Yes

## Response Syntax
<a name="API_PutAwsServiceEvent_ResponseSyntax"></a>

```
HTTP/1.1 202
Content-type: application/json

{
   "eventId": "string",
   "status": "string"
}
```

## Response Elements
<a name="API_PutAwsServiceEvent_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response.

The following data is returned in JSON format by the service.

 ** [eventId](#API_PutAwsServiceEvent_ResponseSyntax) **   <a name="appmonetization-PutAwsServiceEvent-response-eventId"></a>
The ID assigned to the recorded event.
Type: String

 ** [status](#API_PutAwsServiceEvent_ResponseSyntax) **   <a name="appmonetization-PutAwsServiceEvent-response-status"></a>
The processing status of the accepted event.
Type: String
Valid Values: `ACCEPTED`

## Errors
<a name="API_PutAwsServiceEvent_Errors"></a>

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
<a name="API_PutAwsServiceEvent_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/PutAwsServiceEvent)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/PutAwsServiceEvent)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PutAwsServiceEvent)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/PutAwsServiceEvent)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PutAwsServiceEvent)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/PutAwsServiceEvent)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/PutAwsServiceEvent)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/PutAwsServiceEvent)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/PutAwsServiceEvent)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PutAwsServiceEvent)
