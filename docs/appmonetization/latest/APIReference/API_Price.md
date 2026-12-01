---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_Price.html
---

# Price

A monetary amount in a single currency.

## Contents
<a name="API_Price_Contents"></a>

 ** amount **   <a name="appmonetization-Type-Price-amount"></a>
An arbitrary-precision decimal represented as a string (for example, "9.99").
Type: String
Length Constraints: Minimum length of 1. Maximum length of 20.
Pattern: `(0|[1-9][0-9]*)(\.[0-9]+)?`
Required: Yes

 ** currencyCode **   <a name="appmonetization-Type-Price-currencyCode"></a>
The ISO 4217 currency code (three uppercase letters, for example, "USD").
Type: String
Pattern: `[A-Z]{3}`
Required: Yes

## See Also
<a name="API_Price_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/Price)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/Price)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/Price)
