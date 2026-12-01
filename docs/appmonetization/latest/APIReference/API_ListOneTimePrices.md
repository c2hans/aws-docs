---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_ListOneTimePrices.html
---

# ListOneTimePrices

Lists the one-time prices for an app. Returns a paginated list; use the nextToken value to retrieve additional pages.

## Request Syntax
<a name="API_ListOneTimePrices_RequestSyntax"></a>

```
GET /apps/{{appId}}/one-time-price?maxResults={{maxResults}}&nextToken={{nextToken}}&scope={{scope}}&stage={{stage}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListOneTimePrices_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_ListOneTimePrices_RequestSyntax) **   <a name="appmonetization-ListOneTimePrices-request-uri-appId"></a>
The ID of the app whose one-time prices are listed.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [maxResults](#API_ListOneTimePrices_RequestSyntax) **   <a name="appmonetization-ListOneTimePrices-request-uri-maxResults"></a>
The maximum number of one-time prices to return in a single call. To retrieve the remaining results, make another call with the nextToken value that is returned in the response.

 ** [nextToken](#API_ListOneTimePrices_RequestSyntax) **   <a name="appmonetization-ListOneTimePrices-request-uri-nextToken"></a>
The pagination token that is returned by a previous call. Use it to retrieve the next page of results. Omit this parameter on the first call.

 ** [scope](#API_ListOneTimePrices_RequestSyntax) **   <a name="appmonetization-ListOneTimePrices-request-uri-scope"></a>
Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs).
Valid Values: `sandbox | live`
Required: Yes

 ** [stage](#API_ListOneTimePrices_RequestSyntax) **   <a name="appmonetization-ListOneTimePrices-request-uri-stage"></a>
The offering stage to list one-time prices from: DRAFT (the latest authored draft) or PUBLISHED (the published offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox.
Valid Values: `DRAFT | PUBLISHED`

## Request Body
<a name="API_ListOneTimePrices_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListOneTimePrices_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "nextToken": "string",
   "oneTimePrices": [
      {
         "appId": "string",
         "arn": "string",
         "definition": {
            "capacity": number,
            "metricId": "string",
            "name": "string",
            "price": {
               "amount": "string",
               "currencyCode": "string"
            }
         },
         "oneTimePriceId": "string",
         "stage": "string"
      }
   ]
}
```

## Response Elements
<a name="API_ListOneTimePrices_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [nextToken](#API_ListOneTimePrices_ResponseSyntax) **   <a name="appmonetization-ListOneTimePrices-response-nextToken"></a>
The pagination token to use in a subsequent call to retrieve the next page of results. This value is absent when there are no more results to return.
Type: String

 ** [oneTimePrices](#API_ListOneTimePrices_ResponseSyntax) **   <a name="appmonetization-ListOneTimePrices-response-oneTimePrices"></a>
The one-time prices for the app.
Type: Array of [OneTimePrice](API_OneTimePrice.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

## Errors
<a name="API_ListOneTimePrices_Errors"></a>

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
<a name="API_ListOneTimePrices_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/ListOneTimePrices)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/ListOneTimePrices)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/ListOneTimePrices)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/ListOneTimePrices)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/ListOneTimePrices)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/ListOneTimePrices)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/ListOneTimePrices)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/ListOneTimePrices)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/ListOneTimePrices)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/ListOneTimePrices)
