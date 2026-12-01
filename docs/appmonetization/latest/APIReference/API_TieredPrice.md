---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_TieredPrice.html
---

# TieredPrice

A tiered price schedule, selected by the `tiered` arm of `AppQuotaConfig`. Bands count charged units past the free allowance, as TieredOverage bands do. Unlike TieredOverage, which is an overage policy on a flat grant, this is the metric's price model, and its free allowance (includedQuantity) is set separately and may be 0 (tier-priced from the first unit). GRADUATED prices the units within each band at that band's rate and sums; VOLUME prices every charged unit at the rate of the highest band reached.

## Contents
<a name="API_TieredPrice_Contents"></a>

 ** semantics **   <a name="appmonetization-Type-TieredPrice-semantics"></a>
Whether the bands price graduated (each band's units at its own rate, summed) or volume (all charged units at the rate of the band reached).
Type: String
Valid Values: `GRADUATED | VOLUME`
Required: Yes

 ** tiers **   <a name="appmonetization-Type-TieredPrice-tiers"></a>
The ordered price bands, from lowest units to highest. Uses the same TierBand shape (firstUnit/lastUnit/unitPrice) as tiered overage bands.
Type: Array of [TierBand](API_TierBand.md) objects
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Required: Yes

## See Also
<a name="API_TieredPrice_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/TieredPrice)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/TieredPrice)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/TieredPrice)
