---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_ListTargetDomains.html
---

# ListTargetDomains

Lists target domains.

## Request Syntax
<a name="API_ListTargetDomains_RequestSyntax"></a>

```
GET /target-domains?maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListTargetDomains_RequestParameters"></a>

The request uses the following URI parameters.

 ** [maxResults](#API_ListTargetDomains_RequestSyntax) **   <a name="continuum-ListTargetDomains-request-uri-maxResults"></a>
Maximum number of target domains to return.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_ListTargetDomains_RequestSyntax) **   <a name="continuum-ListTargetDomains-request-uri-nextToken"></a>
Token for pagination.
Length Constraints: Minimum length of 1. Maximum length of 2048.

## Request Body
<a name="API_ListTargetDomains_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListTargetDomains_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "nextToken": "string",
   "targetDomainSummaries": [
      {
         "domainName": "string",
         "targetDomainId": "string",
         "verificationStatus": "string"
      }
   ]
}
```

## Response Elements
<a name="API_ListTargetDomains_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [nextToken](#API_ListTargetDomains_ResponseSyntax) **   <a name="continuum-ListTargetDomains-response-nextToken"></a>
Token for next page of results.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.

 ** [targetDomainSummaries](#API_ListTargetDomains_ResponseSyntax) **   <a name="continuum-ListTargetDomains-response-targetDomainSummaries"></a>
List of target domain summaries.
Type: Array of [TargetDomainSummary](API_TargetDomainSummary.md) objects

## Errors
<a name="API_ListTargetDomains_Errors"></a>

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
<a name="API_ListTargetDomains_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/ListTargetDomains)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/ListTargetDomains)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/ListTargetDomains)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/ListTargetDomains)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/ListTargetDomains)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/ListTargetDomains)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/ListTargetDomains)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/ListTargetDomains)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/ListTargetDomains)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/ListTargetDomains)
