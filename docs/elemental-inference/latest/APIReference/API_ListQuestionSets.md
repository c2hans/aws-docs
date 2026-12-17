---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_ListQuestionSets.html
---

# ListQuestionSets

Lists the question sets in your account. The response doesn't include the questions in each question set. To retrieve them, use GetQuestionSet.

## Request Syntax
<a name="API_ListQuestionSets_RequestSyntax"></a>

```
GET /v1/question-sets?maxResults={{maxResults}}&nextToken={{nextToken}} HTTP/1.1
```

## URI Request Parameters
<a name="API_ListQuestionSets_RequestParameters"></a>

The request uses the following URI parameters.

 ** [maxResults](#API_ListQuestionSets_RequestSyntax) **   <a name="elementalinference-ListQuestionSets-request-uri-maxResults"></a>
The maximum number of results to return per API request. Valid range: 1 to 100.
Valid Range: Minimum value of 1. Maximum value of 100.

 ** [nextToken](#API_ListQuestionSets_RequestSyntax) **   <a name="elementalinference-ListQuestionSets-request-uri-nextToken"></a>
The token that identifies the next batch of results to return.

## Request Body
<a name="API_ListQuestionSets_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_ListQuestionSets_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "nextToken": "string",
   "questionSets": [
      {
         "arn": "string",
         "id": "string",
         "latestVersion": "string",
         "name": "string"
      }
   ]
}
```

## Response Elements
<a name="API_ListQuestionSets_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [nextToken](#API_ListQuestionSets_ResponseSyntax) **   <a name="elementalinference-ListQuestionSets-response-nextToken"></a>
The token to use to retrieve the next batch of results.
Type: String

 ** [questionSets](#API_ListQuestionSets_ResponseSyntax) **   <a name="elementalinference-ListQuestionSets-response-questionSets"></a>
A list of QuestionSetSummary objects.
Type: Array of [QuestionSetSummary](API_QuestionSetSummary.md) objects

## Errors
<a name="API_ListQuestionSets_Errors"></a>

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
<a name="API_ListQuestionSets_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/ListQuestionSets)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/ListQuestionSets)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/ListQuestionSets)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/ListQuestionSets)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/ListQuestionSets)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/ListQuestionSets)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/ListQuestionSets)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/ListQuestionSets)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/ListQuestionSets)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/ListQuestionSets)
