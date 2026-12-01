---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError.html
---

# GetUsageLinesEstimatedCostError

 Represents a usage line that couldn't be priced.

## Contents
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError_Contents"></a>

 ** errorCode **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError-errorCode"></a>
 The code associated with the error.
Type: String
Valid Values: `BAD_REQUEST | NOT_FOUND | CONFLICT | INTERNAL_SERVER_ERROR`
Required: Yes

 ** errorMessage **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError-errorMessage"></a>
 The message that describes the error.
Type: String
Required: Yes

 ** key **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError-key"></a>
 The key of the usage line in the request that couldn't be priced.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 10.
Pattern: `[a-zA-Z0-9]*`
Required: Yes

 ** operation **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError-operation"></a>
 The operation of the usage line that couldn't be priced.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 32.
Pattern: `[-a-zA-Z0-9\.\-_:, \/()]*`
Required: Yes

 ** serviceCode **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError-serviceCode"></a>
 The AWS service code of the usage line that couldn't be priced.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 32.
Pattern: `[-a-zA-Z0-9\.\-_:, \/()]*`
Required: Yes

 ** usageType **   <a name="awscostmanagement-Type-AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError-usageType"></a>
 The usage type of the usage line that couldn't be priced.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 128.
Pattern: `[-a-zA-Z0-9\.\-_:, \/()]*`
Required: Yes

## See Also
<a name="API_AWSBCMPricingCalculator_GetUsageLinesEstimatedCostError_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCostError)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCostError)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bcm-pricing-calculator-2024-06-19/GetUsageLinesEstimatedCostError)
