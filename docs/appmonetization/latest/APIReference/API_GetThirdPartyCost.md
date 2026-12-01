---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_GetThirdPartyCost.html
---

# GetThirdPartyCost

Returns a single third-party cost by its identifier. An unknown cost identifier returns a ResourceNotFoundException.

## Request Syntax
<a name="API_GetThirdPartyCost_RequestSyntax"></a>

```
GET /apps/{{appId}}/third-party-cost/{{costId}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetThirdPartyCost_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_GetThirdPartyCost_RequestSyntax) **   <a name="appmonetization-GetThirdPartyCost-request-uri-appId"></a>
The ID of the app.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** [costId](#API_GetThirdPartyCost_RequestSyntax) **   <a name="appmonetization-GetThirdPartyCost-request-uri-costId"></a>
The ID of the cost to return.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[0-9a-z]{1,64}`
Required: Yes

## Request Body
<a name="API_GetThirdPartyCost_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetThirdPartyCost_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "item": {
      "amount": "string",
      "appId": "string",
      "costId": "string",
      "createdAt": number,
      "currency": "string",
      "description": "string",
      "effectiveFrom": "string",
      "effectiveTo": "string",
      "frequency": "string",
      "label": "string",
      "updatedAt": number
   }
}
```

## Response Elements
<a name="API_GetThirdPartyCost_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [item](#API_GetThirdPartyCost_ResponseSyntax) **   <a name="appmonetization-GetThirdPartyCost-response-item"></a>
The requested third-party cost.
Type: [ThirdPartyCostItem](API_ThirdPartyCostItem.md) object

## Errors
<a name="API_GetThirdPartyCost_Errors"></a>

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
<a name="API_GetThirdPartyCost_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/GetThirdPartyCost)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/GetThirdPartyCost)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/GetThirdPartyCost)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/GetThirdPartyCost)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/GetThirdPartyCost)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/GetThirdPartyCost)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/GetThirdPartyCost)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/GetThirdPartyCost)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/GetThirdPartyCost)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/GetThirdPartyCost)
