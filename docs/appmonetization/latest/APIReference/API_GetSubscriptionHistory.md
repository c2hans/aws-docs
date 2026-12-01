---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_GetSubscriptionHistory.html
---

# GetSubscriptionHistory

Returns the historical subscription records for a user. We recommend using pagination to ensure that the operation returns quickly and successfully.

## Request Syntax
<a name="API_GetSubscriptionHistory_RequestSyntax"></a>

```
GET /apps/{{appId}}/subscriptions/{{userId}}/history?effectiveAfter={{effectiveAfter}}&effectiveBefore={{effectiveBefore}}&maxResults={{maxResults}}&nextToken={{nextToken}}&scope={{scope}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetSubscriptionHistory_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_GetSubscriptionHistory_RequestSyntax) **   <a name="appmonetization-GetSubscriptionHistory-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [effectiveAfter](#API_GetSubscriptionHistory_RequestSyntax) **   <a name="appmonetization-GetSubscriptionHistory-request-uri-effectiveAfter"></a>
Returns records whose effectiveDate is at or after this instant (inclusive).

 ** [effectiveBefore](#API_GetSubscriptionHistory_RequestSyntax) **   <a name="appmonetization-GetSubscriptionHistory-request-uri-effectiveBefore"></a>
Returns records whose effectiveDate is before this instant (exclusive).

 ** [maxResults](#API_GetSubscriptionHistory_RequestSyntax) **   <a name="appmonetization-GetSubscriptionHistory-request-uri-maxResults"></a>
The maximum number of items to return in a single page.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_GetSubscriptionHistory_RequestSyntax) **   <a name="appmonetization-GetSubscriptionHistory-request-uri-nextToken"></a>
An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.

 ** [scope](#API_GetSubscriptionHistory_RequestSyntax) **   <a name="appmonetization-GetSubscriptionHistory-request-uri-scope"></a>
Required. The environment: live or sandbox.
Valid Values: `sandbox | live`
Required: Yes

 ** [userId](#API_GetSubscriptionHistory_RequestSyntax) **   <a name="appmonetization-GetSubscriptionHistory-request-uri-userId"></a>
An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Za-z0-9_.~-]+`
Required: Yes

## Request Body
<a name="API_GetSubscriptionHistory_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetSubscriptionHistory_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "items": [
      {
         "appId": "string",
         "billingAnchorDate": number,
         "billingCycle": "string",
         "effectiveAt": number,
         "planId": "string",
         "userId": "string"
      }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_GetSubscriptionHistory_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [items](#API_GetSubscriptionHistory_ResponseSyntax) **   <a name="appmonetization-GetSubscriptionHistory-response-items"></a>
The page of historical subscription records for the user.
Type: Array of [Subscription](API_Subscription.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [nextToken](#API_GetSubscriptionHistory_ResponseSyntax) **   <a name="appmonetization-GetSubscriptionHistory-response-nextToken"></a>
An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.
Type: String

## Errors
<a name="API_GetSubscriptionHistory_Errors"></a>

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
<a name="API_GetSubscriptionHistory_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/GetSubscriptionHistory)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/GetSubscriptionHistory)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/GetSubscriptionHistory)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/GetSubscriptionHistory)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/GetSubscriptionHistory)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/GetSubscriptionHistory)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/GetSubscriptionHistory)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/GetSubscriptionHistory)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/GetSubscriptionHistory)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/GetSubscriptionHistory)
