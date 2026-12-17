---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_ListFunctions.html
---

# ListFunctions

Lists the functions in this account, in this Region. Each entry is a summary. To get the expressions of a function, use GetFunction.

## Request Syntax
<a name="API_ListFunctions_RequestSyntax"></a>

```
GET /v1/functions?maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListFunctions_RequestParameters"></a>

The request uses the following URI parameters.

 ** [maxResults](#API_ListFunctions_RequestSyntax) **   <a name="elementalinference-ListFunctions-request-uri-maxResults"></a>
The maximum number of functions to return in one response. Valid range: 1 to 100. The default is 100.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_ListFunctions_RequestSyntax) **   <a name="elementalinference-ListFunctions-request-uri-nextToken"></a>
The token that identifies the page of results to return. Use the nextToken value from a previous response.

## Request Body
<a name="API_ListFunctions_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListFunctions_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "functions": [
      {
         "arn": "string",
         "contextTypes": [ "string" ],
         "description": "string",
         "id": "string",
         "name": "string",
         "status": "string",
         "target": { ... }
      }
   ],
   "nextToken": "string"
}
```

## Response Elements
<a name="API_ListFunctions_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [functions](#API_ListFunctions_ResponseSyntax) **   <a name="elementalinference-ListFunctions-response-functions"></a>
An array of function summaries.
Type: Array of [FunctionSummary](API_FunctionSummary.md) objects

 ** [nextToken](#API_ListFunctions_ResponseSyntax) **   <a name="elementalinference-ListFunctions-response-nextToken"></a>
The token to use in a subsequent request to get the next page of results. This field is absent when there are no more results.
Type: String

## Errors
<a name="API_ListFunctions_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
HTTP Status Code: 403

 ** InternalServerErrorException **
An internal server error occurred. This is a temporary condition and the request can be retried. If the problem persists, contact AWS Support.
HTTP Status Code: 500

 ** TooManyRequestException **
The request was denied due to request throttling. Too many requests have been made within a given time period. Reduce the frequency of requests and use exponential backoff when retrying.
The error code in a throttling response can be TooManyRequestsException instead of TooManyRequestException. To identify a throttling error, check for HTTP status code 429.
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints specified by the service. Check the error message for details about which parameter or field is invalid and correct the request before retrying.
HTTP Status Code: 400

## See Also
<a name="API_ListFunctions_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/ListFunctions)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/ListFunctions)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/ListFunctions)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/ListFunctions)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/ListFunctions)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/ListFunctions)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/ListFunctions)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/ListFunctions)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/ListFunctions)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/ListFunctions)
