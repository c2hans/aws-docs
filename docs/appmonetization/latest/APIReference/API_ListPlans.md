---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_ListPlans.html
---

# ListPlans

Returns the plans for an app. We recommend using pagination to ensure that the operation returns quickly and successfully.

## Request Syntax
<a name="API_ListPlans_RequestSyntax"></a>

```
GET /apps/{{appId}}/plans?maxResults={{maxResults}}&nextToken={{nextToken}}&scope={{scope}}&stage={{stage}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListPlans_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_ListPlans_RequestSyntax) **   <a name="appmonetization-ListPlans-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [maxResults](#API_ListPlans_RequestSyntax) **   <a name="appmonetization-ListPlans-request-uri-maxResults"></a>
The maximum number of items to return in a single page. Valid range is 1 to 100.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_ListPlans_RequestSyntax) **   <a name="appmonetization-ListPlans-request-uri-nextToken"></a>
An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.

 ** [scope](#API_ListPlans_RequestSyntax) **   <a name="appmonetization-ListPlans-request-uri-scope"></a>
Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs).
Valid Values: `sandbox | live`
Required: Yes

 ** [stage](#API_ListPlans_RequestSyntax) **   <a name="appmonetization-ListPlans-request-uri-stage"></a>
Which offering stage to list plans from: DRAFT (the latest authored draft) or PUBLISHED (the published offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox. A stage with nothing published yet lists as empty.
Valid Values: `DRAFT | PUBLISHED`

## Request Body
<a name="API_ListPlans_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListPlans_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "nextToken": "string",
   "plans": [
      {
         "appId": "string",
         "arn": "string",
         "createdAt": number,
         "definition": {
            "billingCycle": "string",
            "description": "string",
            "includedQuotas": {
               "string" : { ... }
            },
            "name": "string",
            "paymentFailurePolicy": {
               "downgradeToPlanId": "string",
               "retryAttempts": number,
               "retryWindowDays": number
            },
            "subscriptionPrice": {
               "amount": "string",
               "currencyCode": "string"
            },
            "taxCode": "string"
         },
         "planId": "string",
         "stage": "string",
         "updatedAt": number
      }
   ]
}
```

## Response Elements
<a name="API_ListPlans_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [nextToken](#API_ListPlans_ResponseSyntax) **   <a name="appmonetization-ListPlans-response-nextToken"></a>
An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.
Type: String

 ** [plans](#API_ListPlans_ResponseSyntax) **   <a name="appmonetization-ListPlans-response-plans"></a>
The page of plans for the app; each carries the stage it was read from.
Type: Array of [Plan](API_Plan.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

## Errors
<a name="API_ListPlans_Errors"></a>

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
<a name="API_ListPlans_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/ListPlans)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/ListPlans)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/ListPlans)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/ListPlans)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/ListPlans)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/ListPlans)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/ListPlans)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/ListPlans)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/ListPlans)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/ListPlans)
