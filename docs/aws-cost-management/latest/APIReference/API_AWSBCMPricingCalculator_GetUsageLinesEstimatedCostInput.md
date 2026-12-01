---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostInput.html
---

# GetUsageLinesEstimatedCostInput

 Represents a usage line that you want to estimate.

## Contents
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostInput_Contents"></a>

 ** amount **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostInput-amount"></a>
 The usage amount to price for the usage line in the usage type's pricing unit. This value must be 0 or greater.
Type: Double
Valid Range: Minimum value of 0.0.
Required: Yes

 ** key **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostInput-key"></a>
 A unique identifier for the usage line in the request. Use the key to match the usage line with its result in `lineItems` or `errors` in the response.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 10.
Pattern: `[a-zA-Z0-9]*`
Required: Yes

 ** operation **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostInput-operation"></a>
 The operation of the usage line, for example `RunInstances`.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 32.
Pattern: `[-a-zA-Z0-9\.\-_:, \/()]*`
Required: Yes

 ** serviceCode **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostInput-serviceCode"></a>
 The AWS service code of the usage line, for example `AmazonEC2`.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 32.
Pattern: `[-a-zA-Z0-9\.\-_:, \/()]*`
Required: Yes

 ** usageType **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostInput-usageType"></a>
 The usage type of the usage line, for example `BoxUsage:t3.micro`.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 128.
Pattern: `[-a-zA-Z0-9\.\-_:, \/()]*`
Required: Yes

## See Also
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCostInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCostInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCostInput)
