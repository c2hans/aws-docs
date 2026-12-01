---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PutCustomCharges.html
---

# PutCustomCharges

Adds charges that you compute to the end user's next subscription invoice. The charges go to the billing period of the user's current subscription that contains the current time. You don't specify a period.

Each charge has a `chargeId` that you choose. If you submit a `chargeId` again in the same billing period, the existing charge is replaced instead of added again. A `chargeId` belongs to the first billing period that accepts it, so use a value that is unique for this user across all billing periods, such as a UUID or your own invoice line ID.

The request succeeds or fails as a whole: either every charge is accepted or none is. A successful response means that every charge was accepted.

If you submit a `chargeId` after its billing period has ended, the request fails with a `ConflictException`. The charge is already recorded. Don't submit it again under a new `chargeId`, because that bills it twice.

A billing period holds at most 100 `chargeId` values for each user. If a request would exceed 100, it fails with a `ServiceQuotaExceededException`. Submitting a `chargeId` that is already in the period doesn't count toward the limit.

## Request Syntax
<a name="API_PutCustomCharges_RequestSyntax"></a>

```
PUT /apps/{{appId}}/users/{{userId}}/custom-charges?scope={{scope}} HTTP/1.1
Content-type: application/json

{
   "charges": [
      {
         "amount": "{{string}}",
         "chargeId": "{{string}}",
         "currency": "{{string}}",
         "description": "{{string}}",
         "metricId": "{{string}}",
         "taxCode": "{{string}}"
      }
   ]
}
```

## URI Request Parameters
<a name="API_PutCustomCharges_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_PutCustomCharges_RequestSyntax) **   <a name="appmonetization-PutCustomCharges-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [scope](#API_PutCustomCharges_RequestSyntax) **   <a name="appmonetization-PutCustomCharges-request-uri-scope"></a>
Required. The environment: live or sandbox.
Valid Values: `sandbox | live`
Required: Yes

 ** [userId](#API_PutCustomCharges_RequestSyntax) **   <a name="appmonetization-PutCustomCharges-request-uri-userId"></a>
The end user these charges bill.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Za-z0-9_.~-]+`
Required: Yes

## Request Body
<a name="API_PutCustomCharges_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [charges](#API_PutCustomCharges_RequestSyntax) **   <a name="appmonetization-PutCustomCharges-request-charges"></a>
The custom charges to add to this user's next invoice. Stored at the submitted grain; the service never splits a charge. Accepted all-or-nothing.
Type: Array of [CustomCharge](API_CustomCharge.md) objects
Array Members: Minimum number of 1 item. Maximum number of 49 items.
Required: Yes

## Response Syntax
<a name="API_PutCustomCharges_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "billingPeriodEndAt": number,
   "billingPeriodStartAt": number
}
```

## Response Elements
<a name="API_PutCustomCharges_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [billingPeriodEndAt](#API_PutCustomCharges_ResponseSyntax) **   <a name="appmonetization-PutCustomCharges-response-billingPeriodEndAt"></a>
End of the assigned billing period.
Type: Timestamp

 ** [billingPeriodStartAt](#API_PutCustomCharges_ResponseSyntax) **   <a name="appmonetization-PutCustomCharges-response-billingPeriodStartAt"></a>
The billing period the service assigned these charges to, resolved from the user's current subscription. The caller supplies no window; this reports where the charges landed.
Type: Timestamp

## Errors
<a name="API_PutCustomCharges_Errors"></a>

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
<a name="API_PutCustomCharges_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/PutCustomCharges)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/PutCustomCharges)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PutCustomCharges)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/PutCustomCharges)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PutCustomCharges)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/PutCustomCharges)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/PutCustomCharges)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/PutCustomCharges)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/PutCustomCharges)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PutCustomCharges)
