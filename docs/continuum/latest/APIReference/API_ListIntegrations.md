---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ListIntegrations.html
---

# ListIntegrations

Lists the integrations in your account in descending integrationId order.

## Request Syntax
<a name="API_ListIntegrations_RequestSyntax"></a>

```
GET /integrations?maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListIntegrations_RequestParameters"></a>

The request uses the following URI parameters.

 ** [maxResults](#API_ListIntegrations_RequestSyntax) **   <a name="continuum-ListIntegrations-request-uri-maxResults"></a>
The maximum number of results to return in a single call. Must be between 1 and 100.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_ListIntegrations_RequestSyntax) **   <a name="continuum-ListIntegrations-request-uri-nextToken"></a>
A pagination token returned by a previous call, used to retrieve the next page of results.
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Request Body
<a name="API_ListIntegrations_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListIntegrations_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "items": [
      {
         "createdAt": "string",
         "integrationArn": "string",
         "integrationId": "string",
         "integrationType": "string",
         "kmsKeyId": "string",
         "name": "string",
         "providerDetails": { ... },
         "updatedAt": "string"
      }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_ListIntegrations_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [items](#API_ListIntegrations_ResponseSyntax) **   <a name="continuum-ListIntegrations-response-items"></a>
The items.
Type: Array of [IntegrationSummary](API_IntegrationSummary.md) objects

 ** [nextToken](#API_ListIntegrations_ResponseSyntax) **   <a name="continuum-ListIntegrations-response-nextToken"></a>
A pagination token returned by a previous call, used to retrieve the next page of results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListIntegrations_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.
 ** message **
Error description.
HTTP Status Code: 403

 ** InternalServerException **
An unexpected error occurred on the server. Try the request again.
 ** message **
Error description.
HTTP Status Code: 500

 ** ThrottlingException **
The request was denied due to request throttling.
 ** message **
Description of the throttling error.
HTTP Status Code: 429

 ** ValidationException **
The request isn't valid. Check the request parameters and try again.
 ** fieldList **
The fields that failed validation, if the failure is about specific fields.
 ** message **
Error description.
HTTP Status Code: 400

## See Also
<a name="API_ListIntegrations_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/ListIntegrations)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/ListIntegrations)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ListIntegrations)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/ListIntegrations)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ListIntegrations)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/ListIntegrations)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/ListIntegrations)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/ListIntegrations)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/ListIntegrations)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ListIntegrations)
