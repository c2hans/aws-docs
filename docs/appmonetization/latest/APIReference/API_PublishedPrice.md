---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_PublishedPrice.html
---

# PublishedPrice

The developer's current or intended monthly price.

## Contents
<a name="API_PublishedPrice_Contents"></a>

 ** amount **   <a name="appmonetization-Type-PublishedPrice-amount"></a>
The price amount.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 20.
Pattern: `(0|[1-9][0-9]*)(\.[0-9]+)?`
Required: Yes

 ** currencyCode **   <a name="appmonetization-Type-PublishedPrice-currencyCode"></a>
The currency of the price. USD only: another currencyCode is rejected.
Type: String
Pattern: `[A-Z]{3}`
Required: Yes

## See Also
<a name="API_PublishedPrice_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/PublishedPrice)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/PublishedPrice)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/PublishedPrice)
