---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_UpdateAppPaymentRegistration.html
---

# UpdateAppPaymentRegistration

Updates the payment and tax details on an app's payment registration.

## Request Syntax
<a name="API_UpdateAppPaymentRegistration_RequestSyntax"></a>

```
PATCH /apps/{{appId}}/payment?scope={{scope}} HTTP/1.1
Content-type: application/json

{
   "developerAddress": {
      "city": "{{string}}",
      "country": "{{string}}",
      "postalCode": "{{string}}",
      "state": "{{string}}",
      "street1": "{{string}}",
      "street2": "{{string}}"
   },
   "displayName": "{{string}}",
   "email": "{{string}}",
   "invoiceLogo": {{blob}},
   "legalName": "{{string}}",
   "paymentRegistrationId": "{{string}}",
   "supportEmail": "{{string}}",
   "supportPhone": "{{string}}",
   "taxRegistrationNumber": "{{string}}",
   "taxRegistrations": [
      {
         "collectionType": "{{string}}",
         "countryCode": "{{string}}",
         "locality": "{{string}}",
         "registrationId": "{{string}}",
         "registrationType": "{{string}}",
         "state": "{{string}}"
      }
   ]
}
```

## URI Request Parameters
<a name="API_UpdateAppPaymentRegistration_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-uri-appId"></a>
The ID of the app whose payment registration is updated.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [scope](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-uri-scope"></a>
Required. The environment: live or sandbox.
Valid Values: `sandbox | live`
Required: Yes

## Request Body
<a name="API_UpdateAppPaymentRegistration_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [developerAddress](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-developerAddress"></a>
Your business address.
Type: [DeveloperAddress](API_DeveloperAddress.md) object
Required: No

 ** [displayName](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-displayName"></a>
Customer-facing name (doing-business-as) shown to buyers on invoices, distinct from legalName.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: No

 ** [email](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-email"></a>
Your primary contact email for this registration, distinct from supportEmail (the address shown to customers).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 254.
Pattern: `[^@]+@[^@]+`
Required: No

 ** [invoiceLogo](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-invoiceLogo"></a>
Logo printed on the seller's invoices: raw PNG or JPEG bytes, up to 100 KiB. The image type is detected from the bytes. Write-only: the logo is not returned by GetAppPaymentRegistration.
Type: Base64-encoded binary data object
Length Constraints: Minimum length of 1. Maximum length of 102400.
Required: No

 ** [legalName](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-legalName"></a>
Your registered legal name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: No

 ** [paymentRegistrationId](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-paymentRegistrationId"></a>
Binds the app to this payment registration, owned by the caller, or rebinds it from another one. Cannot be combined with legal-detail or contact members. Naming the registration the app already holds succeeds without a write.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: No

 ** [supportEmail](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-supportEmail"></a>
Your support email address, displayed in the invoice footer.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 254.
Pattern: `[^@]+@[^@]+`
Required: No

 ** [supportPhone](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-supportPhone"></a>
Customer-facing support phone number shown to buyers on invoices.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Required: No

 ** [taxRegistrationNumber](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-taxRegistrationNumber"></a>
Your tax registration number (for example, VAT, GST, or EIN).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** [taxRegistrations](#API_UpdateAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-request-taxRegistrations"></a>
The jurisdictions where the seller is registered to collect tax.
Type: Array of [TaxRegistration](API_TaxRegistration.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

## Response Syntax
<a name="API_UpdateAppPaymentRegistration_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "appPaymentRegistration": {
      "additionalAppEligibility": "string",
      "appId": "string",
      "businessType": "string",
      "createdAt": number,
      "developerAddress": {
         "city": "string",
         "country": "string",
         "postalCode": "string",
         "state": "string",
         "street1": "string",
         "street2": "string"
      },
      "displayName": "string",
      "email": "string",
      "legalName": "string",
      "paymentRegistrationId": "string",
      "paymentRegistrationStatus": "string",
      "status": "string",
      "supportEmail": "string",
      "supportPhone": "string",
      "taxRegistrationNumber": "string",
      "taxRegistrations": [
         {
            "collectionType": "string",
            "countryCode": "string",
            "locality": "string",
            "registrationId": "string",
            "registrationType": "string",
            "state": "string"
         }
      ],
      "updatedAt": number
   }
}
```

## Response Elements
<a name="API_UpdateAppPaymentRegistration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [appPaymentRegistration](#API_UpdateAppPaymentRegistration_ResponseSyntax) **   <a name="appmonetization-UpdateAppPaymentRegistration-response-appPaymentRegistration"></a>
The app's updated payment registration.
Type: [AppPaymentRegistration](API_AppPaymentRegistration.md) object

## Errors
<a name="API_UpdateAppPaymentRegistration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller does not have sufficient permission to perform this action.
 ** message **
Human-readable description of the access-denied condition.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
 ** message **
Human-readable description of the conflict.
 ** resourceId **
Identifier of the resource in a conflicting state.
 ** resourceType **
Type of the resource in a conflicting state.
HTTP Status Code: 409

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** message **
Human-readable description of the server error.
 ** retryAfterSeconds **
Advice to clients on when the call can be safely retried.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The referenced resource does not exist.
 ** message **
Human-readable description of the missing resource.
 ** resourceId **
Identifier of the resource that was not found.
 ** resourceType **
Type of the resource that was not found (for example, "App" or "Plan").
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling.
 ** message **
Human-readable description of the throttling condition.
 ** quotaCode **
Service Quotas identifier for the throttled quota.
 ** retryAfterSeconds **
Advice to clients on when the call can be safely retried.
 ** serviceCode **
Service Quotas identifier for the originating service.
HTTP Status Code: 429

 ** ValidationException **
The request failed input validation.
 ** fieldList **
The specific input fields that failed validation, when applicable.
 ** message **
Human-readable description of what failed validation.
 ** reason **
Machine-readable reason the request failed validation, so callers act without parsing the message.
HTTP Status Code: 400

## See Also
<a name="API_UpdateAppPaymentRegistration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/UpdateAppPaymentRegistration)
