---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ListAssociatedCollectors.html
---

# ListAssociatedCollectors

Lists the Collectors currently associated with one Environment in ascending collectorId order. Each entry carries the Collector ARN, so a listed association can be passed straight to DisassociateCollector, including when the Collector belongs to another account. An association recorded before Continuum persisted the ARN is omitted from the response, because without the ARN it cannot be acted on.

## Request Syntax
<a name="API_ListAssociatedCollectors_RequestSyntax"></a>

```
GET /environments/{{environmentId}}/collectors?maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListAssociatedCollectors_RequestParameters"></a>

The request uses the following URI parameters.

 ** [environmentId](#API_ListAssociatedCollectors_RequestSyntax) **   <a name="continuum-ListAssociatedCollectors-request-uri-environmentId"></a>
The identifier of the environment.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+`
Required: Yes

 ** [maxResults](#API_ListAssociatedCollectors_RequestSyntax) **   <a name="continuum-ListAssociatedCollectors-request-uri-maxResults"></a>
The maximum number of results to return in a single call. Must be between 1 and 100.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_ListAssociatedCollectors_RequestSyntax) **   <a name="continuum-ListAssociatedCollectors-request-uri-nextToken"></a>
A pagination token returned by a previous call, used to retrieve the next page of results.
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Request Body
<a name="API_ListAssociatedCollectors_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListAssociatedCollectors_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "associatedCollectors": [
      {
         "collectorArn": "string",
         "collectorId": "string"
      }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_ListAssociatedCollectors_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [associatedCollectors](#API_ListAssociatedCollectors_ResponseSyntax) **   <a name="continuum-ListAssociatedCollectors-response-associatedCollectors"></a>
The associated Collectors.
Type: Array of [AssociatedCollector](API_AssociatedCollector.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.

 ** [nextToken](#API_ListAssociatedCollectors_ResponseSyntax) **   <a name="continuum-ListAssociatedCollectors-response-nextToken"></a>
A pagination token returned by a previous call, used to retrieve the next page of results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Errors
<a name="API_ListAssociatedCollectors_Errors"></a>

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

 ** ResourceNotFoundException **
The resource you requested doesn't exist. Check the identifier and try again.
 ** message **
Error description.
HTTP Status Code: 404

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
<a name="API_ListAssociatedCollectors_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/ListAssociatedCollectors)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/ListAssociatedCollectors)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ListAssociatedCollectors)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/ListAssociatedCollectors)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ListAssociatedCollectors)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/ListAssociatedCollectors)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/ListAssociatedCollectors)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/ListAssociatedCollectors)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/ListAssociatedCollectors)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ListAssociatedCollectors)
