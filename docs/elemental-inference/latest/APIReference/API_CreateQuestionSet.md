---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_CreateQuestionSet.html
---

# CreateQuestionSet

Creates a question set. Use a question set to get answers about content that's specific to your business, in addition to the built-in contextual metadata classifications. A question set contains your own questions. You ask Elemental Inference these questions about each shot or scene of the media in a contextual metadata output, and Elemental Inference answers each question with scores. To use a question set, reference it in the customQuestions property of the contextual metadata configuration of a feed output.

CreateQuestionSet creates the question set with a DRAFT version that contains the questions in the request. To change DRAFT, use UpdateQuestionSet. To publish DRAFT as a numbered version, use CreateQuestionSetVersion. You can't change a published version.

A question set can contain the following types of questions. You must specify at least one question.
+ yesNo – Elemental Inference answers yes or no.
+ yesNoPerOption – Elemental Inference answers yes or no for each option.
+ chooseOne – Elemental Inference chooses one of the options.

A version can contain up to 100 scored items, where each yesNo question, each option of a yesNoPerOption question, and each chooseOne question counts as one item. The name of each question must be unique across all three types.

## Request Syntax
<a name="API_CreateQuestionSet_RequestSyntax"></a>

```
POST /v1/question-set HTTP/1.1
Content-type: application/json

{
   "chooseOne": [
      {
         "name": "{{string}}",
         "options": [
            {
               "name": "{{string}}",
               "text": "{{string}}"
            }
         ],
         "question": "{{string}}"
      }
   ],
   "name": "{{string}}",
   "tags": {
      "{{string}}" : "{{string}}"
   },
   "yesNo": [
      {
         "name": "{{string}}",
         "question": "{{string}}"
      }
   ],
   "yesNoPerOption": [
      {
         "name": "{{string}}",
         "options": [
            {
               "name": "{{string}}",
               "text": "{{string}}"
            }
         ],
         "question": "{{string}}"
      }
   ]
}
```

## URI Request Parameters
<a name="API_CreateQuestionSet_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateQuestionSet_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [chooseOne](#API_CreateQuestionSet_RequestSyntax) **   <a name="elementalinference-CreateQuestionSet-request-chooseOne"></a>
An array of questions that Elemental Inference answers by choosing one of their options. You can specify up to 10 chooseOne questions. An empty array is the same as omitting this property.
Type: Array of [ChooseOneQuestion](API_ChooseOneQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

 ** [name](#API_CreateQuestionSet_RequestSyntax) **   <a name="elementalinference-CreateQuestionSet-request-name"></a>
A user-friendly name for this question set.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`
Required: Yes

 ** [tags](#API_CreateQuestionSet_RequestSyntax) **   <a name="elementalinference-CreateQuestionSet-request-tags"></a>
Optional tags to associate with the question set. You can also add tags later, using TagResource.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** [yesNo](#API_CreateQuestionSet_RequestSyntax) **   <a name="elementalinference-CreateQuestionSet-request-yesNo"></a>
An array of questions that Elemental Inference answers with yes or no. You can specify up to 50 yesNo questions. An empty array is the same as omitting this property.
Type: Array of [YesNoQuestion](API_YesNoQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** [yesNoPerOption](#API_CreateQuestionSet_RequestSyntax) **   <a name="elementalinference-CreateQuestionSet-request-yesNoPerOption"></a>
An array of questions that you ask about each of their options. Elemental Inference answers yes or no for each option. You can specify up to 10 yesNoPerOption questions. An empty array is the same as omitting this property.
Type: Array of [YesNoPerOptionQuestion](API_YesNoPerOptionQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

## Response Syntax
<a name="API_CreateQuestionSet_ResponseSyntax"></a>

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
<a name="API_CreateQuestionSet_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-arn"></a>
The ARN of the question set.
Type: String

 ** [chooseOne](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-chooseOne"></a>
The chooseOne questions that you specified in the request, in the order that you specified them. Elemental Inference doesn't return this property if the request didn't include any chooseOne questions.
Type: Array of [ChooseOneQuestion](API_ChooseOneQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

 ** [description](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-description"></a>
The description of the version. Elemental Inference doesn't return this property for CreateQuestionSet, because the DRAFT version has no description.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\w \-\.',@:;]*`

 ** [id](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-id"></a>
A unique ID that Elemental Inference assigns to the question set.
Type: String
Pattern: `[a-z0-9]{19}`

 ** [latestVersion](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-latestVersion"></a>
The number of the highest version that you have published for this question set. Elemental Inference doesn't return this property for CreateQuestionSet, because a new question set has no published versions.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`

 ** [name](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-name"></a>
The name that you specified in the request.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`

 ** [references](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-references"></a>
A list of feed IDs that reference this version of the question set. For a new question set, the list is empty.
Type: Array of strings
Pattern: `[a-z0-9]{19}`

 ** [sha256](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-sha256"></a>
The SHA-256 hash of the DRAFT version, as 64 lowercase hexadecimal characters. The hash covers the name of the question set and its questions. You can specify this value in a CreateQuestionSetVersion request, so that Elemental Inference publishes DRAFT only if it hasn't changed.
Type: String
Pattern: `[a-f0-9]{64}`

 ** [tags](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-tags"></a>
Any tags that you included when you created the question set.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [version](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-version"></a>
The version that this response describes. For CreateQuestionSet, the version is always DRAFT.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`

 ** [yesNo](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-yesNo"></a>
The yesNo questions that you specified in the request, in the order that you specified them. Elemental Inference doesn't return this property if the request didn't include any yesNo questions.
Type: Array of [YesNoQuestion](API_YesNoQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** [yesNoPerOption](#API_CreateQuestionSet_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSet-response-yesNoPerOption"></a>
The yesNoPerOption questions that you specified in the request, in the order that you specified them. Elemental Inference doesn't return this property if the request didn't include any yesNoPerOption questions.
Type: Array of [YesNoPerOptionQuestion](API_YesNoPerOptionQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

## Errors
<a name="API_CreateQuestionSet_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
HTTP Status Code: 403

 ** ConflictException **
The request could not be completed due to a conflict.
HTTP Status Code: 409

 ** InternalServerErrorException **
An internal server error occurred. This is a temporary condition and the request can be retried. If the problem persists, contact AWS Support.
HTTP Status Code: 500

 ** ServiceQuotaExceededException **
The request was rejected because it would exceed one or more service quotas for your account. Review your service quotas and either delete unused resources or request a quota increase.
HTTP Status Code: 402

 ** TooManyRequestException **
The request was denied due to request throttling. Too many requests have been made within a given time period. Reduce the frequency of requests and use exponential backoff when retrying.
The error code in a throttling response can be TooManyRequestsException instead of TooManyRequestException. To identify a throttling error, check for HTTP status code 429.
HTTP Status Code: 429

 ** ValidationException **
The input fails to satisfy the constraints specified by the service. Check the error message for details about which parameter or field is invalid and correct the request before retrying.
HTTP Status Code: 400

## See Also
<a name="API_CreateQuestionSet_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/CreateQuestionSet)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/CreateQuestionSet)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/CreateQuestionSet)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/CreateQuestionSet)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/CreateQuestionSet)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/CreateQuestionSet)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/CreateQuestionSet)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/CreateQuestionSet)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/CreateQuestionSet)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/CreateQuestionSet)
