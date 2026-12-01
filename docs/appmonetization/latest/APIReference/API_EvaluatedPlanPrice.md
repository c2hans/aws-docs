---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_EvaluatedPlanPrice.html
---

# EvaluatedPlanPrice

Modeled monthly outcome of one price in the request's `planOptions.planPrices`.

## Contents
<a name="API_EvaluatedPlanPrice_Contents"></a>

 ** monthlyProfit **   <a name="appmonetization-Type-EvaluatedPlanPrice-monthlyProfit"></a>
Modeled monthly profit at this price, which can be negative.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 24.
Pattern: `-?(0|[1-9][0-9]*)(\.[0-9]+)?`
Required: Yes

 ** paidShare **   <a name="appmonetization-Type-EvaluatedPlanPrice-paidShare"></a>
Modeled share of potential customers who pay, to 2 decimal places.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: Yes

 ** planCode **   <a name="appmonetization-Type-EvaluatedPlanPrice-planCode"></a>
The plan code this price was evaluated for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** price **   <a name="appmonetization-Type-EvaluatedPlanPrice-price"></a>
The price evaluated: for `pay_as_you_go` with an `actionName` in the request, that action's rate.
Type: [Price](API_Price.md) object
Required: Yes

 ** verdict **   <a name="appmonetization-Type-EvaluatedPlanPrice-verdict"></a>
Viability verdict at this price.
Type: String
Valid Values: `HEALTHY | THIN_MARGIN | NOT_MONETIZABLE | COST_ONLY | COST_NOT_CHECKED`
Required: Yes

 ** creditPacks **   <a name="appmonetization-Type-EvaluatedPlanPrice-creditPacks"></a>
The credit packs at this price, in the same form as the response's `creditPacks`. At the recommended price, equal to `creditPacks`.
Type: Array of [RecommendedCreditPack](API_RecommendedCreditPack.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

 ** plans **   <a name="appmonetization-Type-EvaluatedPlanPrice-plans"></a>
The recommended plans rebuilt at this price by the same rules, in the same form as the response's `plans`: a `pro` price sets Pro's overage rates and the annual plan, and a `pay_as_you_go` rate sets that action's rate. At the recommended price, equal to `plans`.
Type: Array of [RecommendedPlan](API_RecommendedPlan.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

## See Also
<a name="API_EvaluatedPlanPrice_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/EvaluatedPlanPrice)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/EvaluatedPlanPrice)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/EvaluatedPlanPrice)
