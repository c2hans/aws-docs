---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_TaxRegistration.html
---

# TaxRegistration

A jurisdiction where the seller is registered to collect tax.

## Contents
<a name="API_TaxRegistration_Contents"></a>

 ** collectionType **   <a name="appmonetization-Type-TaxRegistration-collectionType"></a>
The country-specific collection type (for example, "state\_sales\_tax", "standard", or "simplified").
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** countryCode **   <a name="appmonetization-Type-TaxRegistration-countryCode"></a>
The ISO 3166-1 alpha-2 country code.
Type: String
Length Constraints: Fixed length of 2.
Pattern: `[A-Z]{2}`
Required: Yes

 ** locality **   <a name="appmonetization-Type-TaxRegistration-locality"></a>
Jurisdiction below the state, as a code rather than a name: a FIPS code in the US, an IBGE code in Brazil. Requires state. Optional.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 16.
Pattern: `[A-Z0-9]+`
Required: No

 ** registrationId **   <a name="appmonetization-Type-TaxRegistration-registrationId"></a>
The tax ID issued for this registration (permit number or tax registration number). Optional.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** registrationType **   <a name="appmonetization-Type-TaxRegistration-registrationType"></a>
Which tax this registration is for, or which entity identifier it carries (for example SALES\_USE for a US state, VAT or GST elsewhere, FEDERAL\_EIN for a US employer identification number). Optional.
Type: String
Valid Values: `SALES_USE | RETAIL_DELIVERY_FEE | VAT | VAT_OSS | VAT_IOSS | GST | FEDERAL_EIN | CPF | CNPJ | SST | TIN | NIP | NPWP | NCID`
Required: No

 ** state **   <a name="appmonetization-Type-TaxRegistration-state"></a>
The state or province code (for example, "NY" or "CA"). Required for US and CA.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

## See Also
<a name="API_TaxRegistration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/TaxRegistration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/TaxRegistration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/TaxRegistration)
