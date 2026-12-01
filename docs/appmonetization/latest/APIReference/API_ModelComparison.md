---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_ModelComparison.html
---

# ModelComparison

Modeled monthly outcome of one pricing model.

## Contents
<a name="API_ModelComparison_Contents"></a>

 ** monthlyProfit **   <a name="appmonetization-Type-ModelComparison-monthlyProfit"></a>
Modeled monthly profit, which can be negative.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 24.
Pattern: `-?(0|[1-9][0-9]*)(\.[0-9]+)?`
Required: Yes

 ** monthlyRevenue **   <a name="appmonetization-Type-ModelComparison-monthlyRevenue"></a>
Modeled monthly revenue.
Type: [Price](API_Price.md) object
Required: Yes

 ** paidShare **   <a name="appmonetization-Type-ModelComparison-paidShare"></a>
Modeled share of potential customers who pay, to 2 decimal places.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: Yes

 ** pricingModel **   <a name="appmonetization-Type-ModelComparison-pricingModel"></a>
The pricing model. With a value estimate a per-use model is listed as PER\_USE, also when `pricingModel` is PER\_USE\_SPLIT; without one the only row is `pricingModel`.
Type: String
Valid Values: `FLAT | TIERED | PER_USE | PER_USE_SPLIT`
Required: Yes

 ** margin **   <a name="appmonetization-Type-ModelComparison-margin"></a>
Profit as a share of revenue, to 2 decimal places. Absent when revenue is zero.
Type: Double
Required: No

## See Also
<a name="API_ModelComparison_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/ModelComparison)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/ModelComparison)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/ModelComparison)
