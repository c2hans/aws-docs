---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GenerationErrorDetail.html
---

# GenerationErrorDetail

The failures in a dataset generation that share an error code.

## Contents
<a name="API_GenerationErrorDetail_Contents"></a>

 ** count **   <a name="BedrockAgentCore-Type-GenerationErrorDetail-count"></a>
The number of sessions and traces that failed with this error code. Absent for a generation that finished before failures were counted by code. In that case, `sessionIds` is a sample.
Type: Integer
Valid Range: Minimum value of 1.
Required: No

 ** errorCode **   <a name="BedrockAgentCore-Type-GenerationErrorDetail-errorCode"></a>
The error code, for example `ACCESS_DENIED` or `EXPIRED_CREDENTIALS`. New codes can be added.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Z][A-Z0-9_]*`
Required: No

 ** errorMessage **   <a name="BedrockAgentCore-Type-GenerationErrorDetail-errorMessage"></a>
A description of the error.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** sessionIds **   <a name="BedrockAgentCore-Type-GenerationErrorDetail-sessionIds"></a>
Up to 10 of the sessions that failed with this error code. Each entry is a session ID, or the ID of a trace named in the request.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 100.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9-_]*`
Required: No

## See Also
<a name="API_GenerationErrorDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GenerationErrorDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GenerationErrorDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GenerationErrorDetail)
