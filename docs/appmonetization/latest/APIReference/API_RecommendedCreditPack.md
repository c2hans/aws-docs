---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_RecommendedCreditPack.html
---

# RecommendedCreditPack

A one-time pack of units of one action.

## Contents
<a name="API_RecommendedCreditPack_Contents"></a>

 ** actionName **   <a name="appmonetization-Type-RecommendedCreditPack-actionName"></a>
An action's key within the recommendation, used in `plans`, `unitPrices` and `creditPacks`: a `name` in the request's `actions`. The developer maps it to the app's metric.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** name **   <a name="appmonetization-Type-RecommendedCreditPack-name"></a>
Pack name shown to buyers.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\p{C}<>]([^\p{C}<>]*[^\p{C}<>])?`
Required: Yes

 ** price **   <a name="appmonetization-Type-RecommendedCreditPack-price"></a>
The pack price.
Type: [Price](API_Price.md) object
Required: Yes

 ** quantity **   <a name="appmonetization-Type-RecommendedCreditPack-quantity"></a>
Units in the pack.
Type: Long
Valid Range: Minimum value of 0.
Required: Yes

## See Also
<a name="API_RecommendedCreditPack_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/RecommendedCreditPack)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/RecommendedCreditPack)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/RecommendedCreditPack)
