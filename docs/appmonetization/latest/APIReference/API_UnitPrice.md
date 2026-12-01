---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_UnitPrice.html
---

# UnitPrice

Price per use of one action.

## Contents
<a name="API_UnitPrice_Contents"></a>

 ** actionName **   <a name="appmonetization-Type-UnitPrice-actionName"></a>
An action's key within the recommendation, used in `plans`, `unitPrices` and `creditPacks`: a `name` in the request's `actions`. The developer maps it to the app's metric.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** price **   <a name="appmonetization-Type-UnitPrice-price"></a>
The price per use.
Type: [Price](API_Price.md) object
Required: Yes

## See Also
<a name="API_UnitPrice_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/UnitPrice)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/UnitPrice)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/UnitPrice)
