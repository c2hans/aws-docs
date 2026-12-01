---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_AppPaymentRegistration.html
---

# AppPaymentRegistration

An app's seller payment and tax registration, including onboarding status and the seller's legal, tax, and contact details. The seller profile fields are personally identifiable information.

## Contents
<a name="API_AppPaymentRegistration_Contents"></a>

 ** appId **   <a name="appmonetization-Type-AppPaymentRegistration-appId"></a>
The ID of the app this registration belongs to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** status **   <a name="appmonetization-Type-AppPaymentRegistration-status"></a>
The onboarding status of the payment registration for this app (ACTIVE, PENDING, or FAILED).
Type: String
Valid Values: `ACTIVE | PENDING | FAILED`
Required: Yes

 ** additionalAppEligibility **   <a name="appmonetization-Type-AppPaymentRegistration-additionalAppEligibility"></a>
Whether a further app may bind to the app's payment registration, and if not, why. Present exactly when paymentRegistrationId is.
Type: String
Valid Values: `ELIGIBLE | ONBOARDING_INCOMPLETE | IDENTITY_PENDING | REGISTRATION_FAILED`
Required: No

 ** businessType **   <a name="appmonetization-Type-AppPaymentRegistration-businessType"></a>
Whether the seller registered as an individual or a registered business.
Type: String
Valid Values: `INDIVIDUAL | REGISTERED_BUSINESS`
Required: No

 ** createdAt **   <a name="appmonetization-Type-AppPaymentRegistration-createdAt"></a>
The time the payment registration was created.
Type: Timestamp
Required: No

 ** developerAddress **   <a name="appmonetization-Type-AppPaymentRegistration-developerAddress"></a>
The seller's postal address.
Type: [DeveloperAddress](API_DeveloperAddress.md) object
Required: No

 ** displayName **   <a name="appmonetization-Type-AppPaymentRegistration-displayName"></a>
Customer-facing name (doing-business-as) shown to buyers on invoices, read from the seller profile.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: No

 ** email **   <a name="appmonetization-Type-AppPaymentRegistration-email"></a>
The seller's primary contact email, read from the seller profile.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 254.
Pattern: `[^@]+@[^@]+`
Required: No

 ** legalName **   <a name="appmonetization-Type-AppPaymentRegistration-legalName"></a>
The seller's registered legal name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: No

 ** paymentRegistrationId **   <a name="appmonetization-Type-AppPaymentRegistration-paymentRegistrationId"></a>
The payment registration the app is bound to. Pass it to UpdateAppPaymentRegistration on another app to bind that app to the same registration. Absent if the app uses a payment registration created before registrations could be shared.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: No

 ** paymentRegistrationStatus **   <a name="appmonetization-Type-AppPaymentRegistration-paymentRegistrationStatus"></a>
The onboarding status of this app's payment registration. It has the same value as `status`. Present exactly when `paymentRegistrationId` is.
Type: String
Valid Values: `ACTIVE | PENDING | FAILED`
Required: No

 ** supportEmail **   <a name="appmonetization-Type-AppPaymentRegistration-supportEmail"></a>
The seller's support email address, displayed in the invoice footer.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 254.
Pattern: `[^@]+@[^@]+`
Required: No

 ** supportPhone **   <a name="appmonetization-Type-AppPaymentRegistration-supportPhone"></a>
Customer-facing support phone number, read from the seller profile.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Required: No

 ** taxRegistrationNumber **   <a name="appmonetization-Type-AppPaymentRegistration-taxRegistrationNumber"></a>
The seller's tax registration number (for example, VAT, GST, or EIN).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** taxRegistrations **   <a name="appmonetization-Type-AppPaymentRegistration-taxRegistrations"></a>
The jurisdictions where the seller is registered to collect tax.
Type: Array of [TaxRegistration](API_TaxRegistration.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** updatedAt **   <a name="appmonetization-Type-AppPaymentRegistration-updatedAt"></a>
The time the payment registration was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_AppPaymentRegistration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/AppPaymentRegistration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/AppPaymentRegistration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/AppPaymentRegistration)
