---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_CheckoutRedirect.html
---

# CheckoutRedirect

A hosted checkout the buyer must complete to pay for a plan.

## Contents
<a name="API_CheckoutRedirect_Contents"></a>

 ** checkoutUrl **   <a name="appmonetization-Type-CheckoutRedirect-checkoutUrl"></a>
An absolute HTTP or HTTPS URL the buyer's browser is redirected to in order to complete payment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

 ** expiresAt **   <a name="appmonetization-Type-CheckoutRedirect-expiresAt"></a>
The time when the checkout session expires.
Type: Timestamp
Required: Yes

## See Also
<a name="API_CheckoutRedirect_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/CheckoutRedirect)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/CheckoutRedirect)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/CheckoutRedirect)
