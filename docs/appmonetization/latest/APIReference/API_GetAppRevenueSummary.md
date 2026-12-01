---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_GetAppRevenueSummary.html
---

# GetAppRevenueSummary

Returns billed revenue for an app for a billing period, grouped by plan.

## Request Syntax
<a name="API_GetAppRevenueSummary_RequestSyntax"></a>

```
POST /apps/{{appId}}/analytics/revenue?scope={{scope}} HTTP/1.1
Content-type: application/json

{
   "filterBy": {
      "{{string}}" : [ "{{string}}" ]
   },
   "groupBy": "{{string}}",
   "period": "{{string}}"
}
```

## URI Request Parameters
<a name="API_GetAppRevenueSummary_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_GetAppRevenueSummary_RequestSyntax) **   <a name="appmonetization-GetAppRevenueSummary-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [scope](#API_GetAppRevenueSummary_RequestSyntax) **   <a name="appmonetization-GetAppRevenueSummary-request-uri-scope"></a>
Required. The environment: live or sandbox.
Valid Values: `sandbox | live`
Required: Yes

## Request Body
<a name="API_GetAppRevenueSummary_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [filterBy](#API_GetAppRevenueSummary_RequestSyntax) **   <a name="appmonetization-GetAppRevenueSummary-request-filterBy"></a>
Filter constraints keyed by dimension. A filter dimension may differ from groupBy.
Type: String to array of strings map
Map Entries: Minimum number of 0 items. Maximum number of 8 items.
Valid Keys: `PLAN`
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** [groupBy](#API_GetAppRevenueSummary_RequestSyntax) **   <a name="appmonetization-GetAppRevenueSummary-request-groupBy"></a>
The breakdown dimension. Defaults to PLAN when omitted.
Type: String
Valid Values: `PLAN`
Required: No

 ** [period](#API_GetAppRevenueSummary_RequestSyntax) **   <a name="appmonetization-GetAppRevenueSummary-request-period"></a>
The billing period, in "YYYY-MM" form. Defaults to the current month when omitted.
Type: String
Length Constraints: Fixed length of 7.
Pattern: `[0-9]{4}-[0-9]{2}`
Required: No

## Response Syntax
<a name="API_GetAppRevenueSummary_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "appId": "string",
   "currency": "string",
   "groupBy": "string",
   "groups": [
      {
         "key": "string",
         "subscriptionRevenue": "string",
         "totalRevenue": "string",
         "usageRevenue": "string",
         "users": number
      }
   ],
   "period": "string",
   "subscriptionRevenue": "string",
   "totalRevenue": "string",
   "updatedAt": number,
   "usageRevenue": "string"
}
```

## Response Elements
<a name="API_GetAppRevenueSummary_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [appId](#API_GetAppRevenueSummary_ResponseSyntax) **   <a name="appmonetization-GetAppRevenueSummary-response-appId"></a>
The ID of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`

 ** [currency](#API_GetAppRevenueSummary_ResponseSyntax) **   <a name="appmonetization-GetAppRevenueSummary-response-currency"></a>
The ISO 4217 currency code of the revenue amounts.
Type: String
Valid Values: `USD`

 ** [groupBy](#API_GetAppRevenueSummary_ResponseSyntax) **   <a name="appmonetization-GetAppRevenueSummary-response-groupBy"></a>
The dimension that the summary is grouped by.
Type: String
Valid Values: `PLAN`

 ** [groups](#API_GetAppRevenueSummary_ResponseSyntax) **   <a name="appmonetization-GetAppRevenueSummary-response-groups"></a>
One row per value of the groupBy dimension (revenue per plan).
Type: Array of [RevenueGroup](API_RevenueGroup.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1000 items.

 ** [period](#API_GetAppRevenueSummary_ResponseSyntax) **   <a name="appmonetization-GetAppRevenueSummary-response-period"></a>
The billing period, in "YYYY-MM" form, that the summary covers.
Type: String
Length Constraints: Fixed length of 7.
Pattern: `[0-9]{4}-[0-9]{2}`

 ** [subscriptionRevenue](#API_GetAppRevenueSummary_ResponseSyntax) **   <a name="appmonetization-GetAppRevenueSummary-response-subscriptionRevenue"></a>
The subscription revenue for the period.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `-?[0-9]+(\.[0-9]+)?`

 ** [totalRevenue](#API_GetAppRevenueSummary_ResponseSyntax) **   <a name="appmonetization-GetAppRevenueSummary-response-totalRevenue"></a>
The total revenue for the period, as the sum of subscription and usage revenue.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `-?[0-9]+(\.[0-9]+)?`

 ** [updatedAt](#API_GetAppRevenueSummary_ResponseSyntax) **   <a name="appmonetization-GetAppRevenueSummary-response-updatedAt"></a>
The time the summary was last updated.
Type: Timestamp

 ** [usageRevenue](#API_GetAppRevenueSummary_ResponseSyntax) **   <a name="appmonetization-GetAppRevenueSummary-response-usageRevenue"></a>
The usage-based revenue for the period.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `-?[0-9]+(\.[0-9]+)?`

## Errors
<a name="API_GetAppRevenueSummary_Errors"></a>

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
<a name="API_GetAppRevenueSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/GetAppRevenueSummary)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/GetAppRevenueSummary)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/GetAppRevenueSummary)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/GetAppRevenueSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/GetAppRevenueSummary)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/GetAppRevenueSummary)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/GetAppRevenueSummary)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/GetAppRevenueSummary)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/GetAppRevenueSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/GetAppRevenueSummary)
