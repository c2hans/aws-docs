---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_GetOneTimePrice.html
---

# GetOneTimePrice

Returns the details of a one-time price.

## Request Syntax
<a name="API_GetOneTimePrice_RequestSyntax"></a>

```
GET /apps/{{appId}}/one-time-price/{{oneTimePriceId}}?scope={{scope}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetOneTimePrice_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_GetOneTimePrice_RequestSyntax) **   <a name="appmonetization-GetOneTimePrice-request-uri-appId"></a>
The ID of the app the one-time price belongs to.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [oneTimePriceId](#API_GetOneTimePrice_RequestSyntax) **   <a name="appmonetization-GetOneTimePrice-request-uri-oneTimePriceId"></a>
The ID of the one-time price to return.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [scope](#API_GetOneTimePrice_RequestSyntax) **   <a name="appmonetization-GetOneTimePrice-request-uri-scope"></a>
Required. The environment: live or sandbox. live reads the published offering; sandbox reads the app's draft (what the sandbox runs).
Valid Values: `sandbox | live`
Required: Yes

## Request Body
<a name="API_GetOneTimePrice_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetOneTimePrice_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "oneTimePrice": {
      "appId": "string",
      "arn": "string",
      "definition": {
         "capacity": number,
         "metricId": "string",
         "name": "string",
         "price": {
            "amount": "string",
            "currencyCode": "string"
         }
      },
      "oneTimePriceId": "string",
      "stage": "string"
   }
}
```

## Response Elements
<a name="API_GetOneTimePrice_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [oneTimePrice](#API_GetOneTimePrice_ResponseSyntax) **   <a name="appmonetization-GetOneTimePrice-response-oneTimePrice"></a>
The requested one-time price.
Type: [OneTimePrice](API_OneTimePrice.md) object

## Errors
<a name="API_GetOneTimePrice_Errors"></a>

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
<a name="API_GetOneTimePrice_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/GetOneTimePrice)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/GetOneTimePrice)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/GetOneTimePrice)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/GetOneTimePrice)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/GetOneTimePrice)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/GetOneTimePrice)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/GetOneTimePrice)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/GetOneTimePrice)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/GetOneTimePrice)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/GetOneTimePrice)
