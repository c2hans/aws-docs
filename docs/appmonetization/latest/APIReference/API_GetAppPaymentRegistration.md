---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_GetAppPaymentRegistration.html
---

# GetAppPaymentRegistration

Returns the current payment registration status and seller profile for an app.

## Request Syntax
<a name="API_GetAppPaymentRegistration_RequestSyntax"></a>

```
GET /apps/{{appId}}/payment?scope={{scope}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetAppPaymentRegistration_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_GetAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-GetAppPaymentRegistration-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [scope](#API_GetAppPaymentRegistration_RequestSyntax) **   <a name="appmonetization-GetAppPaymentRegistration-request-uri-scope"></a>
Required. The environment: live or sandbox.
Valid Values: `sandbox | live`
Required: Yes

## Request Body
<a name="API_GetAppPaymentRegistration_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetAppPaymentRegistration_ResponseSyntax"></a>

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
<a name="API_GetAppPaymentRegistration_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [appPaymentRegistration](#API_GetAppPaymentRegistration_ResponseSyntax) **   <a name="appmonetization-GetAppPaymentRegistration-response-appPaymentRegistration"></a>
The app's current payment registration.
Type: [AppPaymentRegistration](API_AppPaymentRegistration.md) object

## Errors
<a name="API_GetAppPaymentRegistration_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller does not have sufficient permission to perform this action.
 ** message **
Human-readable description of the access-denied condition.
HTTP Status Code: 403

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
<a name="API_GetAppPaymentRegistration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/GetAppPaymentRegistration)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/GetAppPaymentRegistration)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/GetAppPaymentRegistration)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/GetAppPaymentRegistration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/GetAppPaymentRegistration)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/GetAppPaymentRegistration)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/GetAppPaymentRegistration)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/GetAppPaymentRegistration)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/GetAppPaymentRegistration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/GetAppPaymentRegistration)
