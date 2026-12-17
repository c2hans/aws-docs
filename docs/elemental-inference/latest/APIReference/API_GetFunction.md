---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_GetFunction.html
---

# GetFunction

Retrieves the details of a function, including its expressions, the media context that Elemental Inference derived from the request expression, and the feeds that currently reference it.

## Request Syntax
<a name="API_GetFunction_RequestSyntax"></a>

```
GET /v1/function/{{id}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetFunction_RequestParameters"></a>

The request uses the following URI parameters.

 ** [id](#API_GetFunction_RequestSyntax) **   <a name="elementalinference-GetFunction-request-uri-id"></a>
The ID of the function.
Pattern: `[a-z0-9]{19}`
Required: Yes

## Request Body
<a name="API_GetFunction_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetFunction_ResponseSyntax"></a>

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
<a name="API_GetFunction_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [arn](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-arn"></a>
The ARN of the function.
Type: String

 ** [contextTypes](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-contextTypes"></a>
The kinds of media context that this function uses. Elemental Inference derives this field from the media paths that the request expression references; you can't set it. An empty list means that the expression references no media, so Elemental Inference supplies none at run time.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Valid Values: `FRAMES | SUBTITLES | CONTEXTUAL_METADATA | CLIP_METADATA`

 ** [description](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-description"></a>
The description of the function.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[\w \-\.',@:;]*`

 ** [eventBridgeDelivery](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-eventBridgeDelivery"></a>
Indicates whether Elemental Inference also sends this function's results to Amazon EventBridge. With ENABLED, each result that is a JSON object with a top-level `eventBridge` field set to `true` is also sent as a Function Metadata Generated event to the default event bus in your account.
Type: String
Valid Values: `ENABLED | DISABLED`

 ** [id](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-id"></a>
The ID of the function.
Type: String
Pattern: `[a-z0-9]{19}`

 ** [name](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-name"></a>
The name of the function.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`

 ** [references](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-references"></a>
The IDs of the feeds that have a function output, enabled or disabled, that references this function. While this list isn't empty, the function can't be deleted, and its name and target can't be changed.
Type: Array of strings
Pattern: `[a-z0-9]{19}`

 ** [requestExpression](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-requestExpression"></a>
The JSONata expression that builds the request. Elemental Inference evaluates it against the media object of the feed, which holds the media and metadata that the function asked for.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 5120.

 ** [responseExpression](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-responseExpression"></a>
The JSONata expression that selects what to store. Elemental Inference evaluates it against the result as its root: the model response for a Bedrock target, or the output of the request expression for a passthrough target. If a function has no response expression, Elemental Inference stores the entire result.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 5120.

 ** [status](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-status"></a>
The status of the function.
Type: String
Valid Values: `CREATING | AVAILABLE | REFERENCED | DELETING | DELETED`

 ** [tags](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-tags"></a>
The tags associated with the function.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.

 ** [target](#API_GetFunction_ResponseSyntax) **   <a name="elementalinference-GetFunction-response-target"></a>
The destination for the request that the function builds.
Type: [FunctionTarget](API_FunctionTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

## Errors
<a name="API_GetFunction_Errors"></a>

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
<a name="API_GetFunction_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/elementalinference-2018-11-14/GetFunction)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/elementalinference-2018-11-14/GetFunction)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/GetFunction)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/elementalinference-2018-11-14/GetFunction)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/GetFunction)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/elementalinference-2018-11-14/GetFunction)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/elementalinference-2018-11-14/GetFunction)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/elementalinference-2018-11-14/GetFunction)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/elementalinference-2018-11-14/GetFunction)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/GetFunction)
