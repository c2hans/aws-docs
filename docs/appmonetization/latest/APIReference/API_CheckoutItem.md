---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_CheckoutItem.html
---

# CheckoutItem

A single line in a one-time purchase cart: the one-time price to buy and how many units.

## Contents
<a name="API_CheckoutItem_Contents"></a>

 ** oneTimePriceId **   <a name="appmonetization-Type-CheckoutItem-oneTimePriceId"></a>
The id of the one-time price to buy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** quantity **   <a name="appmonetization-Type-CheckoutItem-quantity"></a>
The number of units of the one-time price to buy.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 40.
Required: No

## See Also
<a name="API_CheckoutItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/CheckoutItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/CheckoutItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/CheckoutItem)
