---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PlanOptions.html
---

# PlanOptions

The pricing model and optional plans to consider, prices to evaluate, and the developer's own price. The response's `planOptions.freeTier` and `planOptions.maxTier` report the outcome of the inclusion members. A per-use price has no Free, Max or Annual plan, so `freeTierInclusion`, `maxTierInclusion` or `annualPlanInclusion` INCLUDE together with a `pricingModelPreference` of PER\_USE or PER\_USE\_SPLIT is rejected. A Free plan makes a flat price tiered, so `freeTierInclusion` INCLUDE with FLAT is rejected too: TIERED with `freeTierInclusion` INCLUDE asks for a Free plan.

## Contents
<a name="API_PlanOptions_Contents"></a>

 ** annualPlanInclusion **   <a name="appmonetization-Type-PlanOptions-annualPlanInclusion"></a>
Whether to add an annual plan (`Annual`). Absent: it is added when a subscription (FLAT or TIERED) is recommended, without changing the pricing model, unless every action is used less than once a month on average (`typicalMonthlyUsage` below 1). INCLUDE adds it at any usage and, when the request sends no `pricingModelPreference`, also limits the choice to subscriptions; INCLUDE with a PER\_USE or PER\_USE\_SPLIT preference is rejected. EXCLUDE leaves it out.
Type: String
Valid Values: `INCLUDE | EXCLUDE`
Required: No

 ** creditPackInclusion **   <a name="appmonetization-Type-PlanOptions-creditPackInclusion"></a>
Whether to add one-time credit packs alongside the plans, the response's `creditPacks`. Absent: EXCLUDE. INCLUDE is allowed with every pricing model, per-use included.
Type: String
Valid Values: `INCLUDE | EXCLUDE`
Required: No

 ** freeTierInclusion **   <a name="appmonetization-Type-PlanOptions-freeTierInclusion"></a>
Whether to include a Free plan. Absent: the segment's default, which considers a Free plan for CONSUMER and PROSUMER and not for ENTERPRISE; with a `pricingModelPreference`, a Free plan is considered only for TIERED. INCLUDE with no `pricingModelPreference` limits the choice to TIERED; INCLUDE with a PER\_USE, PER\_USE\_SPLIT or FLAT preference is rejected. The response's `planOptions.freeTier` gives the outcome.
Type: String
Valid Values: `INCLUDE | EXCLUDE`
Required: No

 ** maxTierInclusion **   <a name="appmonetization-Type-PlanOptions-maxTierInclusion"></a>
Whether to include a Max plan for heavy users. On the default menu for CONSUMER and PROSUMER; for ENTERPRISE only when this is INCLUDE. Only with a value estimate: when no action has a value basis (`minutesSaved`, `moneySaved` or `valuePerUse`) and there is no experiential estimate (see `valueKind`), the price is cost-based and this is ignored, with no error: the response has no Max plan and no `planOptions.maxTier` outcome. A Max plan goes with a TIERED or FLAT model, never PER\_USE or PER\_USE\_SPLIT: INCLUDE with a PER\_USE or PER\_USE\_SPLIT preference is rejected, and a per-use model the service chooses has no Max plan. Absent, for CONSUMER and PROSUMER: a TIERED recommendation includes it unless it would clearly lower the modeled profit or almost no paying customer would move up to it; a FLAT one includes it only when it improves the recommendation. Absent, for ENTERPRISE: no Max plan. A TIERED Max is unlimited (`includedQuantity` 1,000,000,000 with NO\_OVERAGE\_THROTTLE) unless its buyers' usage would cost too much of the Max price; then it has an allowance and overage. A FLAT Max always has an allowance.
Type: String
Valid Values: `INCLUDE | EXCLUDE`
Required: No

 ** planPrices **   <a name="appmonetization-Type-PlanOptions-planPrices"></a>
Prices to evaluate instead of the recommended ones, one per plan. Each is evaluated against the same modeled demand and returned in `planOptions.evaluatedPlanPrices`, with the recommended plans and credit packs rebuilt at that price; the recommendation itself does not change. A `pro` price is evaluated with the Max plan as recommended; when that Max would sit too close to the `pro` price, Max is re-priced or left out, as the recommendation does when it moves Pro, and the rendered text says which. A `max` price in the same request does not change this, so a `pro` item is the same as for that `pro` price alone. A `max` price must be above Pro's price, and is evaluated with this request's `pro` price if it has one. Absent: none, and `planOptions.evaluatedPlanPrices` is empty.
Type: Array of [PlanPrice](API_PlanPrice.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

 ** pricingModelPreference **   <a name="appmonetization-Type-PlanOptions-pricingModelPreference"></a>
Pricing model to use instead of letting the service choose. `planOptions.preferenceOutcome` in the response says whether it was used. Absent: the service chooses (`preferenceOutcome` NOT\_REQUESTED). PER\_USE\_SPLIT needs two or more actions. PER\_USE or PER\_USE\_SPLIT with `freeTierInclusion`, `maxTierInclusion` or `annualPlanInclusion` INCLUDE is rejected, and so is FLAT with `freeTierInclusion` INCLUDE.
Type: String
Valid Values: `FLAT | TIERED | PER_USE | PER_USE_SPLIT`
Required: No

 ** publishedPrice **   <a name="appmonetization-Type-PlanOptions-publishedPrice"></a>
Your current or intended monthly price, in USD (another currencyCode is rejected). Shown for comparison, except when no action has a value basis and no comparables are used: then it is the recommended price, raised to cost to serve at the lowest margin in `costs.margins` (0, which is cost, when margins are omitted) when it is below that. Absent: no price is shown for comparison, and the price comes from the value estimate, comparables or cost.
Type: [PublishedPrice](API_PublishedPrice.md) object
Required: No

## See Also
<a name="API_PlanOptions_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PlanOptions)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PlanOptions)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PlanOptions)
