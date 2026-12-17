---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GenerationIdentifiers.html
---

# GenerationIdentifiers

The sessions and traces to generate examples from. Specify at least one session ID or trace ID. A session with more than 100 turns is reported as an error and produces no example.

## Contents
<a name="API_GenerationIdentifiers_Contents"></a>

 ** sessionIds **   <a name="BedrockAgentCore-Type-GenerationIdentifiers-sessionIds"></a>
The IDs of the sessions to use, up to 25.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 25 items.
Length Constraints: Minimum length of 1. Maximum length of 100.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9-_]*`
Required: No

 ** traceIds **   <a name="BedrockAgentCore-Type-GenerationIdentifiers-traceIds"></a>
The IDs of the traces to use, up to 25.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 25 items.
Length Constraints: Fixed length of 32.
Required: No

## See Also
<a name="API_GenerationIdentifiers_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GenerationIdentifiers)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GenerationIdentifiers)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GenerationIdentifiers)
