---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_DeveloperAddress.html
---

# DeveloperAddress

A seller's postal address. All street, city, state, and postal fields are personally identifiable.

## Contents
<a name="API_DeveloperAddress_Contents"></a>

 ** city **   <a name="appmonetization-Type-DeveloperAddress-city"></a>
The city of the street address.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 100.
Required: Yes

 ** country **   <a name="appmonetization-Type-DeveloperAddress-country"></a>
The ISO 3166-1 alpha-2 country code.
Type: String
Length Constraints: Fixed length of 2.
Pattern: `[A-Z]{2}`
Required: Yes

 ** postalCode **   <a name="appmonetization-Type-DeveloperAddress-postalCode"></a>
The postal or ZIP code.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 16.
Required: Yes

 ** state **   <a name="appmonetization-Type-DeveloperAddress-state"></a>
The state or province.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** street1 **   <a name="appmonetization-Type-DeveloperAddress-street1"></a>
The first line of the street address.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

 ** street2 **   <a name="appmonetization-Type-DeveloperAddress-street2"></a>
The second line of the street address.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: No

## See Also
<a name="API_DeveloperAddress_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/DeveloperAddress)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/DeveloperAddress)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/DeveloperAddress)
