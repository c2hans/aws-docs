---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_CostOutcome.html
---

# CostOutcome

How the recommended price relates to cost to serve.

## Contents
<a name="API_CostOutcome_Contents"></a>

 ** coverPrices **   <a name="appmonetization-Type-CostOutcome-coverPrices"></a>
The price that covers cost to serve at each margin above 0 in the request's `costs.margins`. Reference only.
Type: Array of [CostCover](API_CostCover.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: Yes

 ** coverStatus **   <a name="appmonetization-Type-CostOutcome-coverStatus"></a>
Whether the recommended price covers cost to serve as modeled, was raised to cover it, or could not cover it at any price.
Type: String
Valid Values: `MODELED | COVERED | ARITHMETIC | NOT_CHECKED`
Required: Yes

 ** status **   <a name="appmonetization-Type-CostOutcome-status"></a>
Whether the costs behind `verdict` and `costs.breakEven` are complete.
Type: String
Valid Values: `COMPLETE | INCOMPLETE | NOT_CHECKED`
Required: Yes

 ** breakEven **   <a name="appmonetization-Type-CostOutcome-breakEven"></a>
Cost to serve one payer at the expected number of payers, at one tenth and at ten times.
Type: [BreakEvenRange](API_BreakEvenRange.md) object
Required: No

 ** impliedMargin **   <a name="appmonetization-Type-CostOutcome-impliedMargin"></a>
Share of revenue left after cost to serve at the recommended price and expected scale, to 2 decimal places.
Type: Double
Required: No

## See Also
<a name="API_CostOutcome_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/CostOutcome)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/CostOutcome)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/CostOutcome)
