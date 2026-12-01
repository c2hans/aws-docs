---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_BreakEvenPoint.html
---

# BreakEvenPoint

Cost to serve one payer at one modeled scale.

## Contents
<a name="API_BreakEvenPoint_Contents"></a>

 ** costPerPayer **   <a name="appmonetization-Type-BreakEvenPoint-costPerPayer"></a>
Monthly cost to serve one payer, including the payer's share of fixed cost and free users. Up to 4 decimal places.
Type: [Price](API_Price.md) object
Required: Yes

 ** payers **   <a name="appmonetization-Type-BreakEvenPoint-payers"></a>
Modeled number of payers, as a whole number.
Type: Double
Valid Range: Minimum value of 0.
Required: Yes

## See Also
<a name="API_BreakEvenPoint_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/BreakEvenPoint)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/BreakEvenPoint)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/BreakEvenPoint)
