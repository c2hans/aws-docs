---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_UpdateQuestionSet.html
---

# UpdateQuestionSet

Updates the DRAFT version of the specified question set. UpdateQuestionSet doesn't create a version and doesn't change published versions. To publish the updated DRAFT as a new version, use CreateQuestionSetVersion.

UpdateQuestionSet replaces questions one type at a time. For each of yesNo, yesNoPerOption, and chooseOne: if you omit the array, DRAFT keeps its questions of that type. If you include the array, it replaces all the questions of that type in DRAFT. If you include an empty array, DRAFT no longer has questions of that type. The updated DRAFT must follow the same rules as in CreateQuestionSet, and Elemental Inference applies those rules to the questions that DRAFT keeps as well as to the questions in the request.

Feeds that reference the DRAFT version use the updated questions. To make sure that the questions for a feed don't change, reference a published version instead.

## Request Syntax
<a name="API_UpdateQuestionSet_RequestSyntax"></a>

```
PATCH /v1/question-set/{{id}} HTTP/1.1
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
<a name="API_UpdateQuestionSet_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_UpdateQuestionSet_RequestSyntax) **   <a name="elementalinference-UpdateQuestionSet-request-uri-id"></a>
The ID of the question set to update.
Pattern: `[a-z0-9]{19}`
Required: Yes

## Request Body
<a name="API_UpdateQuestionSet_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [chooseOne](#API_UpdateQuestionSet_RequestSyntax) **   <a name="elementalinference-UpdateQuestionSet-request-chooseOne"></a>
An array of questions that Elemental Inference answers by choosing one of their options, to replace all the chooseOne questions in DRAFT. You can specify up to 10 chooseOne questions. If not specified, the chooseOne questions are not changed. To remove all the chooseOne questions, specify an empty array.
Type: Array of [ChooseOneQuestion](API_ChooseOneQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

 ** [name](#API_UpdateQuestionSet_RequestSyntax) **   <a name="elementalinference-UpdateQuestionSet-request-name"></a>
A new name for the question set. If not specified, the name is not changed.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`
Required: No

 ** [yesNo](#API_UpdateQuestionSet_RequestSyntax) **   <a name="elementalinference-UpdateQuestionSet-request-yesNo"></a>
An array of questions that Elemental Inference answers with yes or no, to replace all the yesNo questions in DRAFT. You can specify up to 50 yesNo questions. If not specified, the yesNo questions are not changed. To remove all the yesNo questions, specify an empty array.
Type: Array of [YesNoQuestion](API_YesNoQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** [yesNoPerOption](#API_UpdateQuestionSet_RequestSyntax) **   <a name="elementalinference-UpdateQuestionSet-request-yesNoPerOption"></a>
An array of questions that you ask about each of their options, to replace all the yesNoPerOption questions in DRAFT. You can specify up to 10 yesNoPerOption questions. If not specified, the yesNoPerOption questions are not changed. To remove all the yesNoPerOption questions, specify an empty array.
Type: Array of [YesNoPerOptionQuestion](API_YesNoPerOptionQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

## Response Syntax
<a name="API_UpdateQuestionSet_ResponseSyntax"></a>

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
<a name="API_UpdateQuestionSet_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-arn"></a>
The ARN of the question set.
Type: String

 ** [chooseOne](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-chooseOne"></a>
The chooseOne questions in this version. Elemental Inference doesn't return this property if the version has no chooseOne questions.
Type: Array of [ChooseOneQuestion](API_ChooseOneQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

 ** [description](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-description"></a>
The description of the version. Elemental Inference doesn't return this property for UpdateQuestionSet, because the DRAFT version has no description.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\w \-\.',@:;]*`

 ** [id](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-id"></a>
The ID of the question set.
Type: String
Pattern: `[a-z0-9]{19}`

 ** [latestVersion](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-latestVersion"></a>
The number of the highest version that you have published for this question set, even if you have since deleted that version. Elemental Inference doesn't return this property if you haven't published a version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`

 ** [name](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-name"></a>
The updated or original name of the question set.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`

 ** [references](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-references"></a>
A list of feed IDs that reference the DRAFT version of the question set.
Type: Array of strings
Pattern: `[a-z0-9]{19}`

 ** [sha256](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-sha256"></a>
The SHA-256 hash of the DRAFT version after the update, as 64 lowercase hexadecimal characters. The hash covers the name of the question set and its questions, so it changes when you rename the question set. You can specify this value in a CreateQuestionSetVersion request, so that Elemental Inference publishes DRAFT only if it hasn't changed since this update.
Type: String
Pattern: `[a-f0-9]{64}`

 ** [tags](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-tags"></a>
Any tags associated with the question set.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [version](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-version"></a>
The version that this response describes. For UpdateQuestionSet, the version is always DRAFT.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`

 ** [yesNo](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-yesNo"></a>
The yesNo questions in this version. Elemental Inference doesn't return this property if the version has no yesNo questions.
Type: Array of [YesNoQuestion](API_YesNoQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** [yesNoPerOption](#API_UpdateQuestionSet_ResponseSyntax) **   <a name="elementalinference-UpdateQuestionSet-response-yesNoPerOption"></a>
The yesNoPerOption questions in this version. Elemental Inference doesn't return this property if the version has no yesNoPerOption questions.
Type: Array of [YesNoPerOptionQuestion](API_YesNoPerOptionQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

## Errors
<a name="API_UpdateQuestionSet_Errors"></a>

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
<a name="API_UpdateQuestionSet_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/UpdateQuestionSet)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/UpdateQuestionSet)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/UpdateQuestionSet)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/UpdateQuestionSet)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/UpdateQuestionSet)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/UpdateQuestionSet)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/UpdateQuestionSet)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/UpdateQuestionSet)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/UpdateQuestionSet)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/UpdateQuestionSet)
