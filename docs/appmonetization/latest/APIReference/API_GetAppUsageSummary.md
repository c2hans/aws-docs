---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_GetAppUsageSummary.html
---

# GetAppUsageSummary

Returns usage for an app, grouped by metric (the default), user, or time.

## Request Syntax
<a name="API_GetAppUsageSummary_RequestSyntax"></a>

```
POST /apps/{{appId}}/analytics/usage?scope={{scope}} HTTP/1.1
Content-type: application/json

{
   "endedAt": {{number}},
   "filterBy": {
      "{{string}}" : [ "{{string}}" ]
   },
   "groupBy": "{{string}}",
   "startedAt": {{number}}
}
```

## URI Request Parameters
<a name="API_GetAppUsageSummary_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_GetAppUsageSummary_RequestSyntax) **   <a name="appmonetization-GetAppUsageSummary-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [scope](#API_GetAppUsageSummary_RequestSyntax) **   <a name="appmonetization-GetAppUsageSummary-request-uri-scope"></a>
Required. The environment: live or sandbox.
Valid Values: `sandbox | live`
Required: Yes

## Request Body
<a name="API_GetAppUsageSummary_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [endedAt](#API_GetAppUsageSummary_RequestSyntax) **   <a name="appmonetization-GetAppUsageSummary-request-endedAt"></a>
End of the reporting window. Must be after startedAt, at most 720 hours after it, and not in the future.
Type: Timestamp
Required: Yes

 ** [filterBy](#API_GetAppUsageSummary_RequestSyntax) **   <a name="appmonetization-GetAppUsageSummary-request-filterBy"></a>
Filter constraints keyed by dimension. A filter dimension may differ from groupBy.
Type: String to array of strings map
Map Entries: Minimum number of 0 items. Maximum number of 8 items.
Valid Keys: `METRIC | USER | TIME`
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** [groupBy](#API_GetAppUsageSummary_RequestSyntax) **   <a name="appmonetization-GetAppUsageSummary-request-groupBy"></a>
The breakdown dimension. Defaults to METRIC when omitted.
Type: String
Valid Values: `METRIC | USER | TIME`
Required: No

 ** [startedAt](#API_GetAppUsageSummary_RequestSyntax) **   <a name="appmonetization-GetAppUsageSummary-request-startedAt"></a>
Start of the reporting window.
Type: Timestamp
Required: Yes

## Response Syntax
<a name="API_GetAppUsageSummary_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "appId": "string",
   "endedAt": number,
   "groupBy": "string",
   "groups": [
      {
         "key": "string",
         "metricName": "string",
         "usage": number
      }
   ],
   "startedAt": number,
   "totalEvents": number,
   "updatedAt": number
}
```

## Response Elements
<a name="API_GetAppUsageSummary_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [appId](#API_GetAppUsageSummary_ResponseSyntax) **   <a name="appmonetization-GetAppUsageSummary-response-appId"></a>
The ID of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`

 ** [endedAt](#API_GetAppUsageSummary_ResponseSyntax) **   <a name="appmonetization-GetAppUsageSummary-response-endedAt"></a>
End of the reporting window the summary covers.
Type: Timestamp

 ** [groupBy](#API_GetAppUsageSummary_ResponseSyntax) **   <a name="appmonetization-GetAppUsageSummary-response-groupBy"></a>
The dimension that the summary is grouped by.
Type: String
Valid Values: `METRIC | USER | TIME`

 ** [groups](#API_GetAppUsageSummary_ResponseSyntax) **   <a name="appmonetization-GetAppUsageSummary-response-groups"></a>
One row per value of the groupBy dimension (usage per metric, user, or UTC day).
Type: Array of [UsageGroup](API_UsageGroup.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

 ** [startedAt](#API_GetAppUsageSummary_ResponseSyntax) **   <a name="appmonetization-GetAppUsageSummary-response-startedAt"></a>
Start of the reporting window the summary covers.
Type: Timestamp

 ** [totalEvents](#API_GetAppUsageSummary_ResponseSyntax) **   <a name="appmonetization-GetAppUsageSummary-response-totalEvents"></a>
The total number of usage events counted across the window.
Type: Long

 ** [updatedAt](#API_GetAppUsageSummary_ResponseSyntax) **   <a name="appmonetization-GetAppUsageSummary-response-updatedAt"></a>
The time the summary was last updated.
Type: Timestamp

## Errors
<a name="API_GetAppUsageSummary_Errors"></a>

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
<a name="API_GetAppUsageSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/GetAppUsageSummary)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/GetAppUsageSummary)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/GetAppUsageSummary)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/GetAppUsageSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/GetAppUsageSummary)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/GetAppUsageSummary)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/GetAppUsageSummary)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/GetAppUsageSummary)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/GetAppUsageSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/GetAppUsageSummary)
