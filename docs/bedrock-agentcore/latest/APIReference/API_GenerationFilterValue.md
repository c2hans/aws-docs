---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GenerationFilterValue.html
---

# GenerationFilterValue

The value a filter compares with. Specify exactly one. Attribute filters support all three types. Evaluator filters support `stringValue` and `doubleValue`.

## Contents
<a name="API_GenerationFilterValue_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** booleanValue **   <a name="BedrockAgentCore-Type-GenerationFilterValue-booleanValue"></a>
A Boolean value.
Type: Boolean
Required: No

 ** doubleValue **   <a name="BedrockAgentCore-Type-GenerationFilterValue-doubleValue"></a>
A numeric value.
Type: Double
Required: No

 ** stringValue **   <a name="BedrockAgentCore-Type-GenerationFilterValue-stringValue"></a>
A string value.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

## See Also
<a name="API_GenerationFilterValue_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GenerationFilterValue)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GenerationFilterValue)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GenerationFilterValue)
