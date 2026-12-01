---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage.html
---

# BatchCreateWorkloadEstimateUsage

 Create AWS service usage that you want to model in a Workload Estimate.

**Note**
The `BatchCreateWorkloadEstimateUsage` operation doesn't have its own IAM permission. To authorize this operation for AWS principals, include the permission `bcm-pricing-calculator:CreateWorkloadEstimateUsage` in your policies.

## Request Syntax
<a name="API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_RequestSyntax"></a>

```
{
   "clientToken": "{{string}}",
   "usage": [
      {
         "amount": {{number}},
         "group": "{{string}}",
         "historicalUsage": {
            "billInterval": {
               "end": {{number}},
               "start": {{number}}
            },
            "filterExpression": {
               "and": [
                  "Expression"
               ],
               "costCategories": {
                  "key": "{{string}}",
                  "matchOptions": [ "{{string}}" ],
                  "values": [ "{{string}}" ]
               },
               "dimensions": {
                  "key": "{{string}}",
                  "matchOptions": [ "{{string}}" ],
                  "values": [ "{{string}}" ]
               },
               "not": "Expression",
               "or": [
                  "Expression"
               ],
               "tags": {
                  "key": "{{string}}",
                  "matchOptions": [ "{{string}}" ],
                  "values": [ "{{string}}" ]
               }
            },
            "location": "{{string}}",
            "operation": "{{string}}",
            "serviceCode": "{{string}}",
            "usageAccountId": "{{string}}",
            "usageType": "{{string}}"
         },
         "key": "{{string}}",
         "operation": "{{string}}",
         "serviceCode": "{{string}}",
         "usageAccountId": "{{string}}",
         "usageType": "{{string}}"
      }
   ],
   "workloadEstimateId": "{{string}}"
}
```

## Request Parameters
<a name="API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [clientToken](#API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_RequestSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage-request-clientToken"></a>
 A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\u0021-\u007E]+`
Required: No

 ** [usage](#API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_RequestSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage-request-usage"></a>
 List of usage that you want to model in the Workload estimate.
Type: Array of [BatchCreateWorkloadEstimateUsageEntry](API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsageEntry.md) objects
Array Members: Minimum number of 1 item. Maximum number of 25 items.
Required: Yes

 ** [workloadEstimateId](#API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_RequestSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage-request-workloadEstimateId"></a>
 The ID of the Workload estimate for which you want to create the modeled usage.
Type: String
Length Constraints: Fixed length of 36.
Pattern: `[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}`
Required: Yes

## Response Syntax
<a name="API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_ResponseSyntax"></a>

```
{
   "errors": [
      {
         "errorCode": "string",
         "errorMessage": "string",
         "key": "string"
      }
   ],
   "items": [
      {
         "cost": number,
         "currency": "string",
         "group": "string",
         "historicalUsage": {
            "billInterval": {
               "end": number,
               "start": number
            },
            "filterExpression": {
               "and": [
                  "Expression"
               ],
               "costCategories": {
                  "key": "string",
                  "matchOptions": [ "string" ],
                  "values": [ "string" ]
               },
               "dimensions": {
                  "key": "string",
                  "matchOptions": [ "string" ],
                  "values": [ "string" ]
               },
               "not": "Expression",
               "or": [
                  "Expression"
               ],
               "tags": {
                  "key": "string",
                  "matchOptions": [ "string" ],
                  "values": [ "string" ]
               }
            },
            "location": "string",
            "operation": "string",
            "serviceCode": "string",
            "usageAccountId": "string",
            "usageType": "string"
         },
         "id": "string",
         "key": "string",
         "location": "string",
         "operation": "string",
         "quantity": {
            "amount": number,
            "unit": "string"
         },
         "serviceCode": "string",
         "status": "string",
         "usageAccountId": "string",
         "usageType": "string"
      }
   ]
}
```

## Response Elements
<a name="API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [errors](#API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_ResponseSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage-response-errors"></a>
 Returns the list of errors reason and the usage item keys that can't be created in the Workload estimate.
Type: Array of [BatchCreateWorkloadEstimateUsageError](API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsageError.md) objects

 ** [items](#API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_ResponseSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage-response-items"></a>
 Returns the list of successful usage line items that were created for the Workload estimate.
Type: Array of [BatchCreateWorkloadEstimateUsageItem](API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsageItem.md) objects

## Errors
<a name="API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
 The request is denied because you don't have sufficient permissions to perform this operation. Verify that you have the required permissions and try again.
HTTP Status Code: 400

 ** ConflictException **
 The request couldn't be processed because the resource is in a conflicting state. Verify the resource's current state and retry the request.
 ** resourceId **
 The identifier of the resource that is in a conflicting state.
 ** resourceType **
 The type of the resource that is in a conflicting state.
HTTP Status Code: 400

 ** DataUnavailableException **
 The requested data is currently unavailable.
HTTP Status Code: 400

 ** InternalServerException **
 An internal error has occurred. Retry your request, but if the problem persists, contact AWS support.
 ** retryAfterSeconds **
 An internal error has occurred. Retry your request, but if the problem persists, contact AWS support.
HTTP Status Code: 500

 ** ResourceNotFoundException **
 The specified resource wasn't found.
 ** resourceId **
 The identifier of the resource that wasn't found.
 ** resourceType **
 The type of the resource that wasn't found.
HTTP Status Code: 400

 ** ServiceQuotaExceededException **
 The request would cause you to exceed your service quota.
 ** quotaCode **
 The quota code that was exceeded.
 ** resourceId **
 The identifier of the resource that exceeded quota.
 ** resourceType **
 The type of the resource that exceeded quota.
 ** serviceCode **
 The service code that exceeded quota.
HTTP Status Code: 400

 ** ThrottlingException **
 The request was denied due to request throttling.
 ** quotaCode **
The quota code that exceeded the throttling limit.
 ** retryAfterSeconds **
The service code that exceeded the throttling limit. Retry your request, but if the problem persists, contact AWS support.
 ** serviceCode **
The service code that exceeded the throttling limit.
HTTP Status Code: 400

 ** ValidationException **
 The input provided fails to satisfy the constraints specified by an AWS service.
 ** fieldList **
 The list of fields that are invalid.
 ** reason **
 The reason for the validation exception.
HTTP Status Code: 400

## See Also
<a name="API_AWSBCMPricingCalculator_BatchCreateWorkloadEstimateUsage_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bcm-pricing-calculator-2024-06-19/BatchCreateWorkloadEstimateUsage)
