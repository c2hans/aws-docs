---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_MaxTierOutcome.html
---

# MaxTierOutcome

The Max plan's modeled outcome. Absent when the request's `planOptions.maxTierInclusion` was EXCLUDE, when `segment` is ENTERPRISE and `planOptions.maxTierInclusion` is not INCLUDE, when there is no value estimate (no action has a value basis and there is no experiential estimate, see `valueKind`; the price is then cost-based), and when `pricingModel` is PER\_USE or PER\_USE\_SPLIT. `planOptions.maxTierInclusion` INCLUDE with a PER\_USE or PER\_USE\_SPLIT `planOptions.pricingModelPreference` is rejected; with no preference, a per-use model the service chooses has no Max plan and this is absent.

## Contents
<a name="API_MaxTierOutcome_Contents"></a>

 ** status **   <a name="appmonetization-Type-MaxTierOutcome-status"></a>
Whether a Max plan is included, and why.
Type: String
Valid Values: `INCLUDED | INCLUDED_AS_REQUESTED | NOT_INCLUDED`
Required: Yes

 ** price **   <a name="appmonetization-Type-MaxTierOutcome-price"></a>
The Max plan's price.
Type: [Price](API_Price.md) object
Required: No

## See Also
<a name="API_MaxTierOutcome_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/MaxTierOutcome)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/MaxTierOutcome)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/MaxTierOutcome)
