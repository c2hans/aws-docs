---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PlanPrice.html
---

# PlanPrice

A price to evaluate for one recommended plan, or for one action's rate on the pay-as-you-go plan.

## Contents
<a name="API_PlanPrice_Contents"></a>

 ** planCode **   <a name="appmonetization-Type-PlanPrice-planCode"></a>
Plan code as returned in `plans`, for example `pro`. Each plan code appears once.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** price **   <a name="appmonetization-Type-PlanPrice-price"></a>
Price per billing cycle, or per use for `pay_as_you_go` (at least 0.01). A whole number of cents. USD only: another currencyCode is rejected.
Type: [Price](API_Price.md) object
Required: Yes

 ** actionName **   <a name="appmonetization-Type-PlanPrice-actionName"></a>
With `pay_as_you_go` only: the action this rate is for, one of `actions[].name`; the other actions keep their recommended rates. Absent on `pay_as_you_go`: one rate for every charged action, accepted only when `pricingModel` is PER\_USE.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: No

## See Also
<a name="API_PlanPrice_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PlanPrice)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PlanPrice)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PlanPrice)
