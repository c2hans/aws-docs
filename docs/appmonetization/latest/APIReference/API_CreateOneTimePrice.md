---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_CreateOneTimePrice.html
---

# CreateOneTimePrice

Creates a one-time price for an app. The one-time price exists on the draft (DRAFT) offering until published.

## Request Syntax
<a name="API_CreateOneTimePrice_RequestSyntax"></a>

```
POST /apps/{{appId}}/one-time-price HTTP/1.1
Content-type: application/json

{
   "clientToken": "{{string}}",
   "definition": {
      "capacity": {{number}},
      "metricId": "{{string}}",
      "name": "{{string}}",
      "price": {
         "amount": "{{string}}",
         "currencyCode": "{{string}}"
      }
   },
   "tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_CreateOneTimePrice_RequestParameters"></a>

The request uses the following URI parameters.

 ** [appId](#API_CreateOneTimePrice_RequestSyntax) **   <a name="appmonetization-CreateOneTimePrice-request-uri-appId"></a>
The ID of the app the one-time price belongs to.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

## Request Body
<a name="API_CreateOneTimePrice_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [clientToken](#API_CreateOneTimePrice_RequestSyntax) **   <a name="appmonetization-CreateOneTimePrice-request-clientToken"></a>
A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[!-~]+`
Required: No

 ** [definition](#API_CreateOneTimePrice_RequestSyntax) **   <a name="appmonetization-CreateOneTimePrice-request-definition"></a>
The definition of the one-time price to create, including its display name, price, metric, and credited capacity.
Type: [OneTimePriceDefinition](API_OneTimePriceDefinition.md) object
Required: Yes

 ** [tags](#API_CreateOneTimePrice_RequestSyntax) **   <a name="appmonetization-CreateOneTimePrice-request-tags"></a>
Optional tags to add to the one-time price when it is created. Tagging on create also requires permission for appmonetization:TagResource.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

## Response Syntax
<a name="API_CreateOneTimePrice_ResponseSyntax"></a>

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
<a name="API_CreateOneTimePrice_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [oneTimePrice](#API_CreateOneTimePrice_ResponseSyntax) **   <a name="appmonetization-CreateOneTimePrice-response-oneTimePrice"></a>
The newly created one-time price.
Type: [OneTimePrice](API_OneTimePrice.md) object

## Errors
<a name="API_CreateOneTimePrice_Errors"></a>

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

 ** IdempotencyConflictException **
The clientToken was reused with a request that differs from the original request. Retry the operation with a new clientToken.
 ** message **
Human-readable description of the token conflict. Names clientToken as the field at fault.
HTTP Status Code: 409

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** message **
Human-readable description of the server error.
 ** retryAfterSeconds **
Advice to clients on when the call can be safely retried.
HTTP Status Code: 500

 ** InvalidConfigurationException **
The requested configuration is not valid.
 ** message **
Human-readable description of the invalid configuration.
HTTP Status Code: 422

 ** ResourceNotFoundException **
The referenced resource does not exist.
 ** message **
Human-readable description of the missing resource.
 ** resourceId **
Identifier of the resource that was not found.
 ** resourceType **
Type of the resource that was not found (for example, "App" or "Plan").
HTTP Status Code: 404

 ** RevisionConflictException **
The request's revision does not match the resource's current revision. Retry with the current revision.
 ** currentRevision **
Current revision, so the client can retry without a separate read.
 ** message **
Human-readable description of the revision conflict.
HTTP Status Code: 409

 ** ServiceQuotaExceededException **
The request would cause a service quota to be exceeded.
 ** message **
Human-readable description of the exceeded quota.
 ** quotaCode **
Service Quotas identifier for the exceeded quota.
 ** resourceId **
Identifier of the resource affected.
 ** resourceType **
Type of the resource affected.
 ** serviceCode **
Service Quotas identifier for the originating service.
HTTP Status Code: 402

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
<a name="API_CreateOneTimePrice_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/appmonetization-2022-07-26/CreateOneTimePrice)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/appmonetization-2022-07-26/CreateOneTimePrice)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/CreateOneTimePrice)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/appmonetization-2022-07-26/CreateOneTimePrice)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/CreateOneTimePrice)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/appmonetization-2022-07-26/CreateOneTimePrice)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/appmonetization-2022-07-26/CreateOneTimePrice)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/appmonetization-2022-07-26/CreateOneTimePrice)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/appmonetization-2022-07-26/CreateOneTimePrice)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/CreateOneTimePrice)
