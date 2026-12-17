---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_GetQuestionSet.html
---

# GetQuestionSet

Retrieves information about the specified question set at one version. By default, GetQuestionSet returns the DRAFT version. To retrieve a published version, specify questionSetVersion.

## Request Syntax
<a name="API_GetQuestionSet_RequestSyntax"></a>

```
GET /v1/question-set/{{id}}?questionSetVersion={{questionSetVersion}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetQuestionSet_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_GetQuestionSet_RequestSyntax) **   <a name="elementalinference-GetQuestionSet-request-uri-id"></a>
The ID of the question set to retrieve.
Pattern: `[a-z0-9]{19}`
Required: Yes

 ** [questionSetVersion](#API_GetQuestionSet_RequestSyntax) **   <a name="elementalinference-GetQuestionSet-request-uri-questionSetVersion"></a>
The version of the question set to retrieve: DRAFT or the number of a published version. If you don't specify a version, Elemental Inference returns DRAFT.
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`

## Request Body
<a name="API_GetQuestionSet_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetQuestionSet_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "arn": "string",
   "chooseOne": [
      {
         "name": "string",
         "options": [
            {
               "name": "string",
               "text": "string"
            }
         ],
         "question": "string"
      }
   ],
   "description": "string",
   "id": "string",
   "latestVersion": "string",
   "name": "string",
   "references": [ "string" ],
   "sha256": "string",
   "tags": {
      "string" : "string"
   },
   "version": "string",
   "yesNo": [
      {
         "name": "string",
         "question": "string"
      }
   ],
   "yesNoPerOption": [
      {
         "name": "string",
         "options": [
            {
               "name": "string",
               "text": "string"
            }
         ],
         "question": "string"
      }
   ]
}
```

## Response Elements
<a name="API_GetQuestionSet_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-arn"></a>
The ARN of the question set.
Type: String

 ** [chooseOne](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-chooseOne"></a>
The chooseOne questions in this version. Elemental Inference doesn't return this property if the version has no chooseOne questions.
Type: Array of [ChooseOneQuestion](API_ChooseOneQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

 ** [description](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-description"></a>
The description that you specified when you published this version. Elemental Inference doesn't return this property for DRAFT, or for a version that you published without a description.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\w \-\.',@:;]*`

 ** [id](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-id"></a>
The ID of the question set.
Type: String
Pattern: `[a-z0-9]{19}`

 ** [latestVersion](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-latestVersion"></a>
The number of the highest version that you have published for this question set, even if you have since deleted that version. Elemental Inference doesn't return this property if you haven't published a version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`

 ** [name](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-name"></a>
The name of the question set at this version. For a published version, this is the name that the question set had when the version was published.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`

 ** [references](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-references"></a>
A list of feed IDs that reference this version of the question set. The list doesn't include feeds that reference other versions.
Type: Array of strings
Pattern: `[a-z0-9]{19}`

 ** [sha256](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-sha256"></a>
The SHA-256 hash of this version, as 64 lowercase hexadecimal characters. The hash covers the name of the question set and its questions at this version. For DRAFT, you can specify this value in a CreateQuestionSetVersion request, so that Elemental Inference publishes DRAFT only if it hasn't changed.
Type: String
Pattern: `[a-f0-9]{64}`

 ** [tags](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-tags"></a>
The tags associated with the question set.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [version](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-version"></a>
The version that this response describes: DRAFT or the number of a published version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`

 ** [yesNo](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-yesNo"></a>
The yesNo questions in this version. Elemental Inference doesn't return this property if the version has no yesNo questions.
Type: Array of [YesNoQuestion](API_YesNoQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** [yesNoPerOption](#API_GetQuestionSet_ResponseSyntax) **   <a name="elementalinference-GetQuestionSet-response-yesNoPerOption"></a>
The yesNoPerOption questions in this version. Elemental Inference doesn't return this property if the version has no yesNoPerOption questions.
Type: Array of [YesNoPerOptionQuestion](API_YesNoPerOptionQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

## Errors
<a name="API_GetQuestionSet_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
HTTP Status Code: 403

 ** InternalServerErrorException **
An internal server error occurred. This is a temporary condition and the request can be retried. If the problem persists, contact AWS Support.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The resource specified in the action doesn't exist.
HTTP Status Code: 404

 ** TooManyRequestException **
The request was denied due to request throttling. Too many requests have been made within a given time period. Reduce the frequency of requests and use exponential backoff when retrying.
The error code in a throttling response can be TooManyRequestsException instead of TooManyRequestException. To identify a throttling error, check for HTTP status code 429.
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints specified by the service. Check the error message for details about which parameter or field is invalid and correct the request before retrying.
HTTP Status Code: 400

## See Also
<a name="API_GetQuestionSet_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/GetQuestionSet)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/GetQuestionSet)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/GetQuestionSet)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/GetQuestionSet)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/GetQuestionSet)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/GetQuestionSet)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/GetQuestionSet)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/GetQuestionSet)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/GetQuestionSet)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/GetQuestionSet)
