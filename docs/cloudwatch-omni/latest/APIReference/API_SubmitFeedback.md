---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SubmitFeedback.html
---

# SubmitFeedback

This operation is in preview release for Amazon CloudWatch Omni and is subject to change.

Sends feedback about the CloudWatch Omni observability experience. Describe what was helpful, wrong, or missing in the `text` member. The feedback is recorded against the calling account, which is taken from the caller's identity rather than from the request.

## Request Parameters
<a name="API_SubmitFeedback_RequestParameters"></a>

 ** text **
The feedback to record, as free text — what was helpful, wrong, or missing. A request that omits it, or whose value is only whitespace, returns a ValidationException.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 8192.
Required: Yes

## Errors
<a name="API_SubmitFeedback_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform this action.
 ** errorCode **
The error code associated with the access denial. Not always present.
HTTP Status Code: 403

 ** InternalServerException **
An unexpected error occurred while processing the request.
 ** errorCode **
The error code associated with the internal error.
HTTP Status Code: 500

 ** ThrottlingException **
The request was throttled due to exceeding the allowed request rate.
 ** retryAfterSeconds **
The number of seconds to wait before retrying the request. Not always present.
HTTP Status Code: 429

 ** ValidationException **
A parameter is specified incorrectly.
 ** errorCode **
The error code associated with the validation failure.
HTTP Status Code: 400

## Examples
<a name="API_SubmitFeedback_Examples"></a>

### Send free-text feedback
<a name="API_SubmitFeedback_Example_1"></a>

The following example sends a free-text comment about an observability finding. Payloads are shown as JSON; on the wire they are CBOR-encoded.

#### Sample Request
<a name="API_SubmitFeedback_Example_1_Request"></a>

```
{
  "text": "The observation for the checkout service identified the wrong root cause."
}
```

#### Sample Response
<a name="API_SubmitFeedback_Example_1_Response"></a>

```
{}
```

## See Also
<a name="API_SubmitFeedback_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/cloudwatchomni-2025-01-01/SubmitFeedback)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/cloudwatchomni-2025-01-01/SubmitFeedback)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SubmitFeedback)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/cloudwatchomni-2025-01-01/SubmitFeedback)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SubmitFeedback)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/cloudwatchomni-2025-01-01/SubmitFeedback)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/cloudwatchomni-2025-01-01/SubmitFeedback)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/cloudwatchomni-2025-01-01/SubmitFeedback)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/cloudwatchomni-2025-01-01/SubmitFeedback)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SubmitFeedback)
