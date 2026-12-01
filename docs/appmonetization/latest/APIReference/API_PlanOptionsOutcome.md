---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PlanOptionsOutcome.html
---

# PlanOptionsOutcome

What became of the request's `planOptions`.

## Contents
<a name="API_PlanOptionsOutcome_Contents"></a>

 ** evaluatedPlanPrices **   <a name="appmonetization-Type-PlanOptionsOutcome-evaluatedPlanPrices"></a>
Modeled outcome of each price in the request's `planOptions.planPrices`.
Type: Array of [EvaluatedPlanPrice](API_EvaluatedPlanPrice.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: Yes

 ** preferenceOutcome **   <a name="appmonetization-Type-PlanOptionsOutcome-preferenceOutcome"></a>
Whether the request's `planOptions.pricingModelPreference` was used.
Type: String
Valid Values: `HONORED | NOT_HONORED | NOT_REQUESTED`
Required: Yes

 ** freeTier **   <a name="appmonetization-Type-PlanOptionsOutcome-freeTier"></a>
The Free plan's modeled outcome, or the free trial suggested instead of it.
Type: [FreeTierOutcome](API_FreeTierOutcome.md) object
Required: No

 ** maxTier **   <a name="appmonetization-Type-PlanOptionsOutcome-maxTier"></a>
The Max plan's modeled outcome. On the default menu for CONSUMER and PROSUMER; for ENTERPRISE only when the request's `planOptions.maxTierInclusion` is INCLUDE.
Type: [MaxTierOutcome](API_MaxTierOutcome.md) object
Required: No

## See Also
<a name="API_PlanOptionsOutcome_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PlanOptionsOutcome)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PlanOptionsOutcome)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PlanOptionsOutcome)
