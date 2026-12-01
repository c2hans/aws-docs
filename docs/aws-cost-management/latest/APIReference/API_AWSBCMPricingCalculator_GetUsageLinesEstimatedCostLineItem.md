---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostLineItem.html
---

# GetUsageLinesEstimatedCostLineItem

 Represents the estimated cost of a usage line that was priced.

## Contents
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostLineItem_Contents"></a>

 ** key **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostLineItem-key"></a>
 The key of the usage line in the request.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 10.
Pattern: `[a-zA-Z0-9]*`
Required: Yes

 ** estimatedCost **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostLineItem-estimatedCost"></a>
 The estimated cost of the usage amount in the request.
Type: [GetUsageLinesEstimatedCostEstimatedCost](API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostEstimatedCost.md) object
Required: No

 ** operation **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostLineItem-operation"></a>
 The operation of the usage line.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 32.
Pattern: `[-a-zA-Z0-9\.\-_:, \/()]*`
Required: No

 ** serviceCode **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostLineItem-serviceCode"></a>
 The AWS service code of the usage line.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 32.
Pattern: `[-a-zA-Z0-9\.\-_:, \/()]*`
Required: No

 ** usageType **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostLineItem-usageType"></a>
 The usage type of the usage line.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 128.
Pattern: `[-a-zA-Z0-9\.\-_:, \/()]*`
Required: No

## See Also
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostLineItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCostLineItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCostLineItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCostLineItem)
