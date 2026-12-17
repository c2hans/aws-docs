---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_CreateQuestionSetVersion.html
---

# CreateQuestionSetVersion

Publishes the DRAFT version of the specified question set as a new version. The new version has the same name and questions as DRAFT, and you can't change it. DRAFT doesn't change, so you can continue to update it.

Version numbers start at 1, and each new version has the next number. Elemental Inference never reuses a version number, even after you delete that version.

If DRAFT hasn't changed since the latest published version, Elemental Inference doesn't create a version. Instead, it returns the latest version. A change to the name of the question set counts as a change to DRAFT.

A question set can have a limited number of versions. If the question set already has the maximum number of versions, Elemental Inference returns ServiceQuotaExceededException. To free space for a new version, delete a version that you no longer need, or create a new question set.

## Request Syntax
<a name="API_CreateQuestionSetVersion_RequestSyntax"></a>

```
POST /v1/question-set/{{id}}/versions HTTP/1.1
Content-type: application/json

{
   "description": "{{string}}",
   "sha256": "{{string}}"
}
```

## URI Request Parameters
<a name="API_CreateQuestionSetVersion_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_CreateQuestionSetVersion_RequestSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-request-uri-id"></a>
The ID of the question set whose DRAFT version you want to publish.
Pattern: `[a-z0-9]{19}`
Required: Yes

## Request Body
<a name="API_CreateQuestionSetVersion_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [description](#API_CreateQuestionSetVersion_RequestSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-request-description"></a>
A description of the new version. You can't change the description after Elemental Inference publishes the version. If DRAFT hasn't changed since the latest version, Elemental Inference ignores this value and returns the latest version with its existing description.
The description can be up to 256 characters. It can contain the letters A-Z and a-z, the digits 0-9, underscores, spaces, and the following characters: `- . ' , @ : ;`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\w \-\.',@:;]*`
Required: No

 ** [sha256](#API_CreateQuestionSetVersion_RequestSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-request-sha256"></a>
The SHA-256 hash of the DRAFT version that you want to publish, as returned by GetQuestionSet or UpdateQuestionSet. If you specify this value, Elemental Inference publishes DRAFT only if its current hash matches. If it doesn't match, because DRAFT changed after you retrieved it, the request fails with ConflictException.
If you don't specify this value, Elemental Inference publishes DRAFT as it is when it receives the request.
Type: String
Pattern: `[a-f0-9]{64}`
Required: No

## Response Syntax
<a name="API_CreateQuestionSetVersion_ResponseSyntax"></a>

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
<a name="API_CreateQuestionSetVersion_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-arn"></a>
The ARN of the question set.
Type: String

 ** [chooseOne](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-chooseOne"></a>
The chooseOne questions in this version. Elemental Inference doesn't return this property if the version has no chooseOne questions.
Type: Array of [ChooseOneQuestion](API_ChooseOneQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

 ** [description](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-description"></a>
The description of the version. For a new version, this is the description that you specified in the request. If DRAFT hadn't changed since the latest version, this is the description of that existing version. Elemental Inference doesn't return this property if the version has no description.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\w \-\.',@:;]*`

 ** [id](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-id"></a>
The ID of the question set.
Type: String
Pattern: `[a-z0-9]{19}`

 ** [latestVersion](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-latestVersion"></a>
The number of the highest version that you have published for this question set. It's the same as version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`

 ** [name](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-name"></a>
The name of the question set at this version.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`

 ** [references](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-references"></a>
A list of feed IDs that reference this version of the question set. For a new version, the list is empty.
Type: Array of strings
Pattern: `[a-z0-9]{19}`

 ** [sha256](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-sha256"></a>
The SHA-256 hash of the version, as 64 lowercase hexadecimal characters. It's the same as the hash of the DRAFT version that Elemental Inference published.
Type: String
Pattern: `[a-f0-9]{64}`

 ** [tags](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-tags"></a>
Any tags associated with the question set.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [version](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-version"></a>
The number of the version that Elemental Inference published. If DRAFT hadn't changed since the latest version, this is the number of that existing version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`

 ** [yesNo](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-yesNo"></a>
The yesNo questions in this version. Elemental Inference doesn't return this property if the version has no yesNo questions.
Type: Array of [YesNoQuestion](API_YesNoQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.

 ** [yesNoPerOption](#API_CreateQuestionSetVersion_ResponseSyntax) **   <a name="elementalinference-CreateQuestionSetVersion-response-yesNoPerOption"></a>
The yesNoPerOption questions in this version. Elemental Inference doesn't return this property if the version has no yesNoPerOption questions.
Type: Array of [YesNoPerOptionQuestion](API_YesNoPerOptionQuestion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.

## Errors
<a name="API_CreateQuestionSetVersion_Errors"></a>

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
<a name="API_CreateQuestionSetVersion_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/CreateQuestionSetVersion)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/CreateQuestionSetVersion)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/CreateQuestionSetVersion)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/CreateQuestionSetVersion)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/CreateQuestionSetVersion)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/CreateQuestionSetVersion)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/CreateQuestionSetVersion)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/CreateQuestionSetVersion)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/CreateQuestionSetVersion)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/CreateQuestionSetVersion)
