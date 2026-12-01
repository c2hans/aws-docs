---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PricingAnalysis.html
---

# PricingAnalysis

How the recommendation compares with other pricing models.

## Contents
<a name="API_PricingAnalysis_Contents"></a>

 ** modelComparison **   <a name="appmonetization-Type-PricingAnalysis-modelComparison"></a>
Modeled outcome of each pricing model compared, under the same modeled demand.
Type: Array of [ModelComparison](API_ModelComparison.md) objects
Array Members: Minimum number of 0 items. Maximum number of 4 items.
Required: Yes

 ** pricingModelCaveats **   <a name="appmonetization-Type-PricingAnalysis-pricingModelCaveats"></a>
Caveats on the comparison of pricing models by modeled profit. Empty when none applies or none was checked (see `PricingModelCaveat`).
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Valid Values: `CLOSE_CALL | CHECKOUT_DROP_OFF`
Required: Yes

 ** frictionAlternative **   <a name="appmonetization-Type-PricingAnalysis-frictionAlternative"></a>
The pricing model the comparison would pick if every pricing model lost the same share of buyers at checkout. Present when `pricingModelCaveats` has CHECKOUT\_DROP\_OFF.
Type: String
Valid Values: `FLAT | TIERED | PER_USE | PER_USE_SPLIT`
Required: No

## See Also
<a name="API_PricingAnalysis_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PricingAnalysis)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PricingAnalysis)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PricingAnalysis)
