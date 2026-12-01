---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_UpdatePlan.html
---

# UpdatePlan

Updates an existing plan. Only a draft plan, one that has never been published, can be modified. After a plan is published, all of its fields are frozen and any update is rejected with a ConflictException. To change the terms of a published plan, archive it and create a new plan.

## Request Syntax
<a name="API_UpdatePlan_RequestSyntax"></a>

```
PUT /apps/{{appId}}/plans/{{planId}} HTTP/1.1
Content-type: application/json

{
   "definition": {
      "billingCycle": "{{string}}",
      "description": "{{string}}",
      "includedQuotas": {
         "{{string}}" : { ... }
      },
      "name": "{{string}}",
      "paymentFailurePolicy": {
         "downgradeToPlanId": "{{string}}",
         "retryAttempts": {{number}},
         "retryWindowDays": {{number}}
      },
      "subscriptionPrice": {
         "amount": "{{string}}",
         "currencyCode": "{{string}}"
      },
      "taxCode": "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_UpdatePlan_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_UpdatePlan_RequestSyntax) **   <a name="appmonetization-UpdatePlan-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [planId](#API_UpdatePlan_RequestSyntax) **   <a name="appmonetization-UpdatePlan-request-uri-planId"></a>
The identifier of the plan. AWS App Monetization generates this value when you create the plan. It is unique within the app and is never reused. Treat it as opaque.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9-]+`
Required: Yes

## Request Body
<a name="API_UpdatePlan_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [definition](#API_UpdatePlan_RequestSyntax) **   <a name="appmonetization-UpdatePlan-request-definition"></a>
The plan's updated pricing and packaging definition.
Type: [PlanDefinition](API_PlanDefinition.md) object
Required: Yes

## Response Syntax
<a name="API_UpdatePlan_ResponseSyntax"></a>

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
<a name="API_UpdatePlan_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [plan](#API_UpdatePlan_ResponseSyntax) **   <a name="appmonetization-UpdatePlan-response-plan"></a>
The updated plan.
Type: [Plan](API_Plan.md) object

## Errors
<a name="API_UpdatePlan_Errors"></a>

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

 ** InvalidConfigurationException **
The requested configuration is not valid.
 ** message **
Human-readable description of the invalid configuration.
HTTP Status Code: 422

 ** ResourceNotFoundException **
The referenced resource does not exist.
 ** message **
Human-readable description of the missing resource.
 ** resourceId **
Identifier of the resource that was not found.
 ** resourceType **
Type of the resource that was not found (for example, "App" or "Plan").
HTTP Status Code: 404

 ** RevisionConflictException **
The request's revision does not match the resource's current revision. Retry with the current revision.
 ** currentRevision **
Current revision, so the client can retry without a separate read.
 ** message **
Human-readable description of the revision conflict.
HTTP Status Code: 409

 ** ServiceQuotaExceededException **
The request would cause a service quota to be exceeded.
 ** message **
Human-readable description of the exceeded quota.
 ** quotaCode **
Service Quotas identifier for the exceeded quota.
 ** resourceId **
Identifier of the resource affected.
 ** resourceType **
Type of the resource affected.
 ** serviceCode **
Service Quotas identifier for the originating service.
HTTP Status Code: 402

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
<a name="API_UpdatePlan_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/UpdatePlan)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/UpdatePlan)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/UpdatePlan)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/UpdatePlan)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/UpdatePlan)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/UpdatePlan)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/UpdatePlan)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/UpdatePlan)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/UpdatePlan)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/UpdatePlan)
