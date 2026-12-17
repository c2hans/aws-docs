---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_CreateFunction.html
---

# CreateFunction

Creates a function. A function analyzes a feed by building a request from the feed's media and metadata, optionally sending that request to an Amazon Bedrock model in your account, and publishing the result to the feed's metadata timeline.

A function runs only after you attach it to a feed as a function output. For more information, see [Using functions](https://docs.aws.amazon.com/elemental-inference/latest/userguide/functions.html) in the *AWS Elemental Inference User Guide*.

## Request Syntax
<a name="API_CreateFunction_RequestSyntax"></a>

```
POST /v1/function HTTP/1.1
Content-type: application/json

{
   "description": "{{string}}",
   "eventBridgeDelivery": "{{string}}",
   "name": "{{string}}",
   "requestExpression": "{{string}}",
   "responseExpression": "{{string}}",
   "tags": {
      "{{string}}" : "{{string}}"
   },
   "target": { ... }
}
```

## URI Request Parameters
<a name="API_CreateFunction_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateFunction_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [description](#API_CreateFunction_RequestSyntax) **   <a name="elementalinference-CreateFunction-request-description"></a>
The description of the function. Maximum length: 1,024 characters.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[\w \-\.',@:;]*`
Required: No

 ** [eventBridgeDelivery](#API_CreateFunction_RequestSyntax) **   <a name="elementalinference-CreateFunction-request-eventBridgeDelivery"></a>
Specifies whether Elemental Inference also sends this function's results to Amazon EventBridge. Elemental Inference sends a result only when the result is a JSON object with a top-level `eventBridge` field set to `true`. It sends the result, unchanged, as a Function Metadata Generated event to the default event bus in your account, after the result is available from GetMetadata. If the result is larger than 64 KB, the event has `resultOmitted` set to `true` in place of the result.
Valid values:
+ ENABLED – Elemental Inference sends each marked result as an event.
+ DISABLED (default) – Elemental Inference doesn't send events.
For a Bedrock target, ENABLED requires a response expression, because the model response itself never has a top-level `eventBridge` field. A feed output that runs a function with ENABLED can't use a fixedInterval trigger shorter than 4 seconds.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

 ** [name](#API_CreateFunction_RequestSyntax) **   <a name="elementalinference-CreateFunction-request-name"></a>
A name for this function.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`
Required: Yes

 ** [requestExpression](#API_CreateFunction_RequestSyntax) **   <a name="elementalinference-CreateFunction-request-requestExpression"></a>
The JSONata expression that builds the request. Elemental Inference evaluates it against the media object of the feed, which holds the media and metadata that the function asked for. Maximum length: 5,120 characters.
When you save the function, Elemental Inference evaluates the expression against sample media and rejects it if the evaluation fails. For a Bedrock target, the result must be a JSON object; Elemental Inference doesn't check that the object is a valid request body for the model. The expression can reference at most one of media.transcript, media.contextual, and media.clip. For a passthrough target, it can't reference media.frames.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 5120.
Required: Yes

 ** [responseExpression](#API_CreateFunction_RequestSyntax) **   <a name="elementalinference-CreateFunction-request-responseExpression"></a>
The JSONata expression that selects what to store. Elemental Inference evaluates it against the result as its root: the model response for a Bedrock target, or the output of the request expression for a passthrough target. If a function has no response expression, Elemental Inference stores the entire result. Maximum length: 5,120 characters.
When you save the function, Elemental Inference checks that the expression is valid JSONata. For a passthrough target, it also evaluates the request and response expressions together against sample media, and rejects them if they produce no value.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 5120.
Required: No

 ** [tags](#API_CreateFunction_RequestSyntax) **   <a name="elementalinference-CreateFunction-request-tags"></a>
The tags to associate with this function.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** [target](#API_CreateFunction_RequestSyntax) **   <a name="elementalinference-CreateFunction-request-target"></a>
The destination for the request that the function builds.
Type: [FunctionTarget](API_FunctionTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

## Response Syntax
<a name="API_CreateFunction_ResponseSyntax"></a>

```
HTTP/1.1 202
Content-type: application/json

{
   "arn": "string",
   "contextTypes": [ "string" ],
   "description": "string",
   "eventBridgeDelivery": "string",
   "id": "string",
   "name": "string",
   "references": [ "string" ],
   "requestExpression": "string",
   "responseExpression": "string",
   "status": "string",
   "tags": {
      "string" : "string"
   },
   "target": { ... }
}
```

## Response Elements
<a name="API_CreateFunction_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-arn"></a>
The ARN of the function.
Type: String

 ** [contextTypes](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-contextTypes"></a>
The kinds of media context that this function uses. Elemental Inference derives this field from the media paths that the request expression references; you can't set it. An empty list means that the expression references no media, so Elemental Inference supplies none at run time.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Valid Values: `FRAMES | SUBTITLES | CONTEXTUAL_METADATA | CLIP_METADATA`

 ** [description](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-description"></a>
The description of the function.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[\w \-\.',@:;]*`

 ** [eventBridgeDelivery](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-eventBridgeDelivery"></a>
Indicates whether Elemental Inference also sends this function's results to Amazon EventBridge. With ENABLED, each result that is a JSON object with a top-level `eventBridge` field set to `true` is also sent as a Function Metadata Generated event to the default event bus in your account.
Type: String
Valid Values: `ENABLED | DISABLED`

 ** [id](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-id"></a>
The ID of the function.
Type: String
Pattern: `[a-z0-9]{19}`

 ** [name](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-name"></a>
The name of the function.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`

 ** [references](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-references"></a>
The IDs of the feeds that have a function output, enabled or disabled, that references this function. While this list isn't empty, the function can't be deleted, and its name and target can't be changed.
Type: Array of strings
Pattern: `[a-z0-9]{19}`

 ** [requestExpression](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-requestExpression"></a>
The JSONata expression that builds the request. Elemental Inference evaluates it against the media object of the feed, which holds the media and metadata that the function asked for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 5120.

 ** [responseExpression](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-responseExpression"></a>
The JSONata expression that selects what to store. Elemental Inference evaluates it against the result as its root: the model response for a Bedrock target, or the output of the request expression for a passthrough target. If a function has no response expression, Elemental Inference stores the entire result.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 5120.

 ** [status](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-status"></a>
The status of the function. A successful request returns CREATING. The function is ready to use as soon as the request succeeds.
Type: String
Valid Values: `CREATING | AVAILABLE | REFERENCED | DELETING | DELETED`

 ** [tags](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-tags"></a>
The tags associated with the function.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [target](#API_CreateFunction_ResponseSyntax) **   <a name="elementalinference-CreateFunction-response-target"></a>
The destination for the request that the function builds.
Type: [FunctionTarget](API_FunctionTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

## Errors
<a name="API_CreateFunction_Errors"></a>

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
<a name="API_CreateFunction_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/CreateFunction)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/CreateFunction)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/CreateFunction)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/CreateFunction)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/CreateFunction)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/CreateFunction)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/CreateFunction)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/CreateFunction)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/CreateFunction)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/CreateFunction)
