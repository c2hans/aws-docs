---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_RecommendedQuota.html
---

# RecommendedQuota

Included units of one action in a plan.

## Contents
<a name="API_RecommendedQuota_Contents"></a>

 ** actionName **   <a name="appmonetization-Type-RecommendedQuota-actionName"></a>
An action's key within the recommendation, used in `plans`, `unitPrices` and `creditPacks`: a `name` in the request's `actions`. The developer maps it to the app's metric.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** includedQuantity **   <a name="appmonetization-Type-RecommendedQuota-includedQuantity"></a>
The number of units included.
Type: Long
Valid Range: Minimum value of 0.
Required: Yes

 ** overagePolicy **   <a name="appmonetization-Type-RecommendedQuota-overagePolicy"></a>
What happens to usage past the included units.
Type: String
Valid Values: `NO_OVERAGE_THROTTLE | APPLY_FIXED_OVERAGE | APPLY_TIERED_OVERAGE`
Required: Yes

 ** overagePrice **   <a name="appmonetization-Type-RecommendedQuota-overagePrice"></a>
Price per unit past the included quantity. With APPLY\_FIXED\_OVERAGE only. Overage is not capped.
Type: [Price](API_Price.md) object
Required: No

## See Also
<a name="API_RecommendedQuota_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/RecommendedQuota)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/RecommendedQuota)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/RecommendedQuota)
