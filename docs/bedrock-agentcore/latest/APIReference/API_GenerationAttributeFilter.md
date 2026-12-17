---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GenerationAttributeFilter.html
---

# GenerationAttributeFilter

A condition on a session attribute.

## Contents
<a name="API_GenerationAttributeFilter_Contents"></a>

 ** key **   <a name="BedrockAgentCore-Type-GenerationAttributeFilter-key"></a>
The attribute key.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9._-]+`
Required: Yes

 ** operator **   <a name="BedrockAgentCore-Type-GenerationAttributeFilter-operator"></a>
How to compare the attribute with `value`.
Type: String
Valid Values: `Equals | NotEquals | GreaterThan | LessThan | GreaterThanOrEqual | LessThanOrEqual | Contains | NotContains`
Required: Yes

 ** value **   <a name="BedrockAgentCore-Type-GenerationAttributeFilter-value"></a>
The value to compare the attribute with.
Type: [GenerationFilterValue](API_GenerationFilterValue.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

## See Also
<a name="API_GenerationAttributeFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GenerationAttributeFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GenerationAttributeFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GenerationAttributeFilter)
