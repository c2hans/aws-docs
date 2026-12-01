---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_RecommendedPlan.html
---

# RecommendedPlan

One recommended plan.

## Contents
<a name="API_RecommendedPlan_Contents"></a>

 ** billingCycle **   <a name="appmonetization-Type-RecommendedPlan-billingCycle"></a>
How often the plan bills, as in CreatePlan's `definition.billingCycle`.
Type: String
Valid Values: `MONTHLY | ANNUAL | ONE_TIME`
Required: Yes

 ** downgradePlanCodes **   <a name="appmonetization-Type-RecommendedPlan-downgradePlanCodes"></a>
Plan codes a subscriber can downgrade to, cheapest first.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** includedQuotas **   <a name="appmonetization-Type-RecommendedPlan-includedQuotas"></a>
Units included per action, with what happens past them.
Type: Array of [RecommendedQuota](API_RecommendedQuota.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: Yes

 ** name **   <a name="appmonetization-Type-RecommendedPlan-name"></a>
Plan name shown to buyers, for example `Pro` or `Annual`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: Yes

 ** planCode **   <a name="appmonetization-Type-RecommendedPlan-planCode"></a>
This plan's key within the recommendation, for example `pro`. The request's `planOptions.planPrices`, and this plan's `upgradePlanCodes` and `downgradePlanCodes`, refer to plans by it. It is not a PlanId: CreatePlan assigns the PlanId when the plan is created.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** price **   <a name="appmonetization-Type-RecommendedPlan-price"></a>
Subscription price per billing cycle.
Type: [Price](API_Price.md) object
Required: Yes

 ** upgradePlanCodes **   <a name="appmonetization-Type-RecommendedPlan-upgradePlanCodes"></a>
Plan codes a subscriber can upgrade to, cheapest first.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

## See Also
<a name="API_RecommendedPlan_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/RecommendedPlan)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/RecommendedPlan)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/RecommendedPlan)
