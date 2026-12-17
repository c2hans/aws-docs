---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_UpdateFunction.html
---

# UpdateFunction

Updates a function. Include only the parameters that you want to change; parameters that you don't include aren't affected. Elemental Inference validates the updated expressions in the same way as CreateFunction.

While a feed references the function, you can change only its expressions and its description, and you can set eventBridgeDelivery to DISABLED but not to ENABLED. The request expression must keep referencing the same media context, as reported in contextTypes. Changing an expression changes the behavior of every feed that references the function.

## Request Syntax
<a name="API_UpdateFunction_RequestSyntax"></a>

```
PATCH /v1/function/{{id}} HTTP/1.1
Content-type: application/json

{
   "description": "{{string}}",
   "eventBridgeDelivery": "{{string}}",
   "name": "{{string}}",
   "requestExpression": "{{string}}",
   "responseExpression": "{{string}}",
   "target": { ... }
}
```

## URI Request Parameters
<a name="API_UpdateFunction_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_UpdateFunction_RequestSyntax) **   <a name="elementalinference-UpdateFunction-request-uri-id"></a>
The ID of the function.
Pattern: `[a-z0-9]{19}`
Required: Yes

## Request Body
<a name="API_UpdateFunction_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [description](#API_UpdateFunction_RequestSyntax) **   <a name="elementalinference-UpdateFunction-request-description"></a>
A new description for the function.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[\w \-\.',@:;]*`
Required: No

 ** [eventBridgeDelivery](#API_UpdateFunction_RequestSyntax) **   <a name="elementalinference-UpdateFunction-request-eventBridgeDelivery"></a>
Specifies whether Elemental Inference also sends this function's marked results to Amazon EventBridge, as described for CreateFunction. If you omit this parameter, the current value is kept. While a feed references the function, you can change this value to DISABLED, but not to ENABLED.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

 ** [name](#API_UpdateFunction_RequestSyntax) **   <a name="elementalinference-UpdateFunction-request-name"></a>
A new name for the function. You can't change the name while the function is referenced by a feed.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`
Required: No

 ** [requestExpression](#API_UpdateFunction_RequestSyntax) **   <a name="elementalinference-UpdateFunction-request-requestExpression"></a>
A new request expression for the function. Elemental Inference derives contextTypes again from the new expression. While a feed references the function, the new expression must reference the same media context as the current one.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 5120.
Required: No

 ** [responseExpression](#API_UpdateFunction_RequestSyntax) **   <a name="elementalinference-UpdateFunction-request-responseExpression"></a>
A new response expression for the function. To remove the response expression, specify an empty string. A function with a Bedrock target and eventBridgeDelivery set to ENABLED must keep a response expression.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 5120.
Required: No

 ** [target](#API_UpdateFunction_RequestSyntax) **   <a name="elementalinference-UpdateFunction-request-target"></a>
A new target for the function. You can't change the target while the function is referenced by a feed.
Type: [FunctionTarget](API_FunctionTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## Response Syntax
<a name="API_UpdateFunction_ResponseSyntax"></a>

```
HTTP/1.1 200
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
<a name="API_UpdateFunction_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-arn"></a>
The ARN of the function.
Type: String

 ** [contextTypes](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-contextTypes"></a>
The kinds of media context that this function uses. Elemental Inference derives this field from the media paths that the request expression references; you can't set it. An empty list means that the expression references no media, so Elemental Inference supplies none at run time.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Valid Values: `FRAMES | SUBTITLES | CONTEXTUAL_METADATA | CLIP_METADATA`

 ** [description](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-description"></a>
The description of the function.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[\w \-\.',@:;]*`

 ** [eventBridgeDelivery](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-eventBridgeDelivery"></a>
Indicates whether Elemental Inference also sends this function's results to Amazon EventBridge. With ENABLED, each result that is a JSON object with a top-level `eventBridge` field set to `true` is also sent as a Function Metadata Generated event to the default event bus in your account.
Type: String
Valid Values: `ENABLED | DISABLED`

 ** [id](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-id"></a>
The ID of the function.
Type: String
Pattern: `[a-z0-9]{19}`

 ** [name](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-name"></a>
The name of the function.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`

 ** [references](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-references"></a>
The IDs of the feeds that have a function output, enabled or disabled, that references this function. While this list isn't empty, the function can't be deleted, and its name and target can't be changed.
Type: Array of strings
Pattern: `[a-z0-9]{19}`

 ** [requestExpression](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-requestExpression"></a>
The JSONata expression that builds the request. Elemental Inference evaluates it against the media object of the feed, which holds the media and metadata that the function asked for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 5120.

 ** [responseExpression](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-responseExpression"></a>
The JSONata expression that selects what to store. Elemental Inference evaluates it against the result as its root: the model response for a Bedrock target, or the output of the request expression for a passthrough target. If a function has no response expression, Elemental Inference stores the entire result.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 5120.

 ** [status](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-status"></a>
The status of the function.
Type: String
Valid Values: `CREATING | AVAILABLE | REFERENCED | DELETING | DELETED`

 ** [tags](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-tags"></a>
The tags associated with the function.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [target](#API_UpdateFunction_ResponseSyntax) **   <a name="elementalinference-UpdateFunction-response-target"></a>
The destination for the request that the function builds.
Type: [FunctionTarget](API_FunctionTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

## Errors
<a name="API_UpdateFunction_Errors"></a>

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
<a name="API_UpdateFunction_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/UpdateFunction)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/UpdateFunction)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/UpdateFunction)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/UpdateFunction)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/UpdateFunction)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/UpdateFunction)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/UpdateFunction)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/UpdateFunction)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/UpdateFunction)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/UpdateFunction)
