---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_GetPlan.html
---

# GetPlan

Returns the details of a plan.

## Request Syntax
<a name="API_GetPlan_RequestSyntax"></a>

```
GET /apps/{{appId}}/plans/{{planId}}?scope={{scope}}&stage={{stage}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetPlan_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_GetPlan_RequestSyntax) **   <a name="appmonetization-GetPlan-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [planId](#API_GetPlan_RequestSyntax) **   <a name="appmonetization-GetPlan-request-uri-planId"></a>
The identifier of the plan. AWS App Monetization generates this value when you create the plan. It is unique within the app and is never reused. Treat it as opaque.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9-]+`
Required: Yes

 ** [scope](#API_GetPlan_RequestSyntax) **   <a name="appmonetization-GetPlan-request-uri-scope"></a>
Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs).
Valid Values: `sandbox | live`
Required: Yes

 ** [stage](#API_GetPlan_RequestSyntax) **   <a name="appmonetization-GetPlan-request-uri-stage"></a>
The offering stage to read the plan from: DRAFT (the latest draft) or PUBLISHED (the offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox.
Valid Values: `DRAFT | PUBLISHED`

## Request Body
<a name="API_GetPlan_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetPlan_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "plan": {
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
}
```

## Response Elements
<a name="API_GetPlan_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [plan](#API_GetPlan_ResponseSyntax) **   <a name="appmonetization-GetPlan-response-plan"></a>
The requested plan.
Type: [Plan](API_Plan.md) object

## Errors
<a name="API_GetPlan_Errors"></a>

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
<a name="API_GetPlan_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/GetPlan)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/GetPlan)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/GetPlan)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/GetPlan)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/GetPlan)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/GetPlan)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/GetPlan)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/GetPlan)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/GetPlan)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/GetPlan)
