---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_TieredOverage.html
---

# TieredOverage

A tiered overage schedule: how usage beyond a plan's included allowance is priced across bands.

## Contents
<a name="API_TieredOverage_Contents"></a>

 ** semantics **   <a name="appmonetization-Type-TieredOverage-semantics"></a>
Whether the bands price graduated (each band's units at its own rate, summed) or volume (all charged units at the rate of the band reached).
Type: String
Valid Values: `GRADUATED | VOLUME`
Required: Yes

 ** tiers **   <a name="appmonetization-Type-TieredOverage-tiers"></a>
The ordered price bands, from lowest units to highest.
Type: Array of [TierBand](API_TierBand.md) objects
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Required: Yes

## See Also
<a name="API_TieredOverage_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/TieredOverage)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/TieredOverage)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/TieredOverage)
