---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_DeleteQuestionSetVersion.html
---

# DeleteQuestionSetVersion

Deletes a published version of the specified question set. You can't delete a version while a feed references it, including an archived feed. You can't restore a deleted version, and Elemental Inference doesn't reuse its number.

You can't delete the DRAFT version on its own. To delete DRAFT, delete the question set by using DeleteQuestionSet.

Deleting a version doesn't change the latestVersion of the question set, even if you delete the highest version.

## Request Syntax
<a name="API_DeleteQuestionSetVersion_RequestSyntax"></a>

```
DELETE /v1/question-set/{{id}}/versions/{{questionSetVersion}} HTTP/1.1
```

## URI Request Parameters
<a name="API_DeleteQuestionSetVersion_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_DeleteQuestionSetVersion_RequestSyntax) **   <a name="elementalinference-DeleteQuestionSetVersion-request-uri-id"></a>
The ID of the question set that contains the version.
Pattern: `[a-z0-9]{19}`
Required: Yes

 ** [questionSetVersion](#API_DeleteQuestionSetVersion_RequestSyntax) **   <a name="elementalinference-DeleteQuestionSetVersion-request-uri-questionSetVersion"></a>
The number of the published version to delete. You can't specify DRAFT.
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `[1-9][0-9]*`
Required: Yes

## Request Body
<a name="API_DeleteQuestionSetVersion_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_DeleteQuestionSetVersion_ResponseSyntax"></a>

```
HTTP/1.1 200
```

## Response Elements
<a name="API_DeleteQuestionSetVersion_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_DeleteQuestionSetVersion_Errors"></a>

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
<a name="API_DeleteQuestionSetVersion_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/DeleteQuestionSetVersion)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/DeleteQuestionSetVersion)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/DeleteQuestionSetVersion)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/DeleteQuestionSetVersion)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/DeleteQuestionSetVersion)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/DeleteQuestionSetVersion)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/DeleteQuestionSetVersion)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/DeleteQuestionSetVersion)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/DeleteQuestionSetVersion)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/DeleteQuestionSetVersion)
