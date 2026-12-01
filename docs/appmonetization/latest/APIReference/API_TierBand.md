---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_TierBand.html
---

# TierBand

One band of a tiered price or overage schedule: a unit range and the per-unit price that applies within it.

## Contents
<a name="API_TierBand_Contents"></a>

 ** firstUnit **   <a name="appmonetization-Type-TierBand-firstUnit"></a>
The first unit covered by this band.
Type: Long
Valid Range: Minimum value of 1.
Required: Yes

 ** unitPrice **   <a name="appmonetization-Type-TierBand-unitPrice"></a>
The per-unit price charged within this band.
Type: [Price](API_Price.md) object
Required: Yes

 ** lastUnit **   <a name="appmonetization-Type-TierBand-lastUnit"></a>
The last unit covered by this band. Absent on the final, unbounded band.
Type: Long
Valid Range: Minimum value of 1.
Required: No

## See Also
<a name="API_TierBand_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/TierBand)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/TierBand)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/TierBand)
