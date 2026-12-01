---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_GetMetricUsage.html
---

# GetMetricUsage

Returns a user's raw per-metric usage over a caller-supplied window. Usage is aggregated by event time with each metric's aggregation function: summed or counted, or the largest value for a MAX metric, in the environment the scope selects (the live app or its sandbox). It returns usage only: it does not resolve the user's plan, apply quota, or attribute usage to a plan. Combine it with GetSubscriptionHistory to compute charges for each plan the user was on, or compare it against a plan's allowance to make an entitlement decision.

Usage is read at hour resolution: startedAt is floored to its hour and endedAt is rounded up to the next hour boundary, so the window read can be wider than the requested one.

Paginated over the app's metric set: one page of per-metric usage per call, continued with nextToken. The window is fixed across a pagination sequence.

## Request Syntax
<a name="API_GetMetricUsage_RequestSyntax"></a>

```
GET /apps/{{appId}}/users/{{userId}}/usage?endedAt={{endedAt}}&maxResults={{maxResults}}&nextToken={{nextToken}}&scope={{scope}}&startedAt={{startedAt}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetMetricUsage_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_GetMetricUsage_RequestSyntax) **   <a name="appmonetization-GetMetricUsage-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [endedAt](#API_GetMetricUsage_RequestSyntax) **   <a name="appmonetization-GetMetricUsage-request-uri-endedAt"></a>
Exclusive end of the reporting window. Must be after startedAt; the window may span at most 744 hours (31 days, the longest monthly billing period). Must not be in the future beyond a small clock-skew allowance.
Required: Yes

 ** [maxResults](#API_GetMetricUsage_RequestSyntax) **   <a name="appmonetization-GetMetricUsage-request-uri-maxResults"></a>
Maximum number of per-metric usage entries to return in this page (1-25, default 25).
Valid Range: Minimum value of 1. Maximum value of 25.

 ** [nextToken](#API_GetMetricUsage_RequestSyntax) **   <a name="appmonetization-GetMetricUsage-request-uri-nextToken"></a>
Opaque continuation token from a prior response. The window (startedAt/endedAt) must be unchanged across a pagination sequence.

 ** [scope](#API_GetMetricUsage_RequestSyntax) **   <a name="appmonetization-GetMetricUsage-request-uri-scope"></a>
Required. The environment: live or sandbox. sandbox reads the app's isolated test environment. Usage is kept separately per environment.
Valid Values: `sandbox | live`
Required: Yes

 ** [startedAt](#API_GetMetricUsage_RequestSyntax) **   <a name="appmonetization-GetMetricUsage-request-uri-startedAt"></a>
Inclusive start of the reporting window (half-open [startedAt, endedAt)).
Required: Yes

 ** [userId](#API_GetMetricUsage_RequestSyntax) **   <a name="appmonetization-GetMetricUsage-request-uri-userId"></a>
The end user whose usage is read. Do not include personally identifiable or otherwise sensitive data in this value.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Za-z0-9_.~-]+`
Required: Yes

## Request Body
<a name="API_GetMetricUsage_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetMetricUsage_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "nextToken": "string",
   "usage": [
      {
         "metricId": "string",
         "quantity": "string"
      }
   ]
}
```

## Response Elements
<a name="API_GetMetricUsage_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [nextToken](#API_GetMetricUsage_ResponseSyntax) **   <a name="appmonetization-GetMetricUsage-response-nextToken"></a>
Opaque continuation token. Present when more metrics remain; pass it back (with the same window) to read the next page. Absent on the last page.
Type: String

 ** [usage](#API_GetMetricUsage_ResponseSyntax) **   <a name="appmonetization-GetMetricUsage-response-usage"></a>
One entry per metric in this page, carrying its usage over the window. A metric with no events in the window is returned with usage = 0.
Type: Array of [MetricUsage](API_MetricUsage.md) objects
Array Members: Minimum number of 0 items. Maximum number of 25 items.

## Errors
<a name="API_GetMetricUsage_Errors"></a>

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
<a name="API_GetMetricUsage_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/GetMetricUsage)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/GetMetricUsage)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/GetMetricUsage)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/GetMetricUsage)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/GetMetricUsage)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/GetMetricUsage)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/GetMetricUsage)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/GetMetricUsage)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/GetMetricUsage)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/GetMetricUsage)
