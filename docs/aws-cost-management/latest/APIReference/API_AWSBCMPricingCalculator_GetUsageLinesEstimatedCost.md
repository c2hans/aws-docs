---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost.html
---

# GetUsageLinesEstimatedCost

 Retrieves the estimated cost of a list of usage lines. Each usage line identifies a billing line by its service code, usage type, and operation, and includes the usage amount to price. The estimate is based on AWS pricing data and the rate type you choose. It doesn't include taxes, and your actual charges depend on your usage.

 The response includes the estimated cost of each usage line that was priced. It also includes each usage line that couldn't be priced, and the reason it couldn't be priced.

## Request Syntax
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_RequestSyntax"></a>

```
{
   "rateType": "{{string}}",
   "usage": [
      {
         "amount": {{number}},
         "key": "{{string}}",
         "operation": "{{string}}",
         "serviceCode": "{{string}}",
         "usageType": "{{string}}"
      }
   ]
}
```

## Request Parameters
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [rateType](#API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_RequestSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_GetUsageLinesEstimatedCost-request-rateType"></a>
 The type of pricing rates to use to estimate the cost of the usage lines. You can only use a rate type that your Pricing Calculator rate preferences allow. If you use billing transfer as a bill source account, you can only use BEFORE\_DISCOUNTS
Type: String
Valid Values: `BEFORE_DISCOUNTS | AFTER_DISCOUNTS | AFTER_DISCOUNTS_AND_COMMITMENTS`
Required: Yes

 ** [usage](#API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_RequestSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_GetUsageLinesEstimatedCost-request-usage"></a>
 The usage lines that you want to estimate. You can include up to 500 usage lines in a request.
Type: Array of [GetUsageLinesEstimatedCostInput](API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostInput.md) objects
Array Members: Minimum number of 1 item. Maximum number of 500 items.
Required: Yes

## Response Syntax
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_ResponseSyntax"></a>

```
{
   "currency": "string",
   "errors": [
      {
         "errorCode": "string",
         "errorMessage": "string",
         "key": "string",
         "operation": "string",
         "serviceCode": "string",
         "usageType": "string"
      }
   ],
   "lineItems": [
      {
         "estimatedCost": {
            "cost": number,
            "currency": "string",
            "usageAmount": number,
            "usageUnit": "string"
         },
         "key": "string",
         "operation": "string",
         "serviceCode": "string",
         "usageType": "string"
      }
   ],
   "rateType": "string",
   "totalCost": number
}
```

## Response Elements
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [currency](#API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_ResponseSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_GetUsageLinesEstimatedCost-response-currency"></a>
 The currency of the costs in the response.
Type: String
Valid Values: `USD`

 ** [errors](#API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_ResponseSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_GetUsageLinesEstimatedCost-response-errors"></a>
 The usage lines that couldn't be priced, and the reason that each one couldn't be priced.
Type: Array of [GetUsageLinesEstimatedCostError](API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError.md) objects

 ** [lineItems](#API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_ResponseSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_GetUsageLinesEstimatedCost-response-lineItems"></a>
 The estimated cost of each usage line that was priced.
Type: Array of [GetUsageLinesEstimatedCostLineItem](API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostLineItem.md) objects

 ** [rateType](#API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_ResponseSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_GetUsageLinesEstimatedCost-response-rateType"></a>
 The type of pricing rates used to estimate the cost of the usage lines.
Type: String
Valid Values: `BEFORE_DISCOUNTS | AFTER_DISCOUNTS | AFTER_DISCOUNTS_AND_COMMITMENTS`

 ** [totalCost](#API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_ResponseSyntax) **   <a name="awscostmanagement-AWSBCMPricingCalculator_GetUsageLinesEstimatedCost-response-totalCost"></a>
 The sum of the estimated costs of all usage lines that were priced. Usage lines returned in `errors` aren't included.
Type: Double

## Errors
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
 The request is denied because you don't have sufficient permissions to perform this operation. Verify that you have the required permissions and try again.
HTTP Status Code: 400

 ** DataUnavailableException **
 The requested data is currently unavailable.
HTTP Status Code: 400

 ** InternalServerException **
 An internal error has occurred. Retry your request, but if the problem persists, contact AWS support.
 ** retryAfterSeconds **
 An internal error has occurred. Retry your request, but if the problem persists, contact AWS support.
HTTP Status Code: 500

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
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCost_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCost)
