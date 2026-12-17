---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_CustomDataIdentifier.html
---

# CustomDataIdentifier

A custom data identifier, defined by a regular expression.

## Contents
<a name="API_CustomDataIdentifier_Contents"></a>

 ** name **   <a name="BedrockAgentCore-Type-CustomDataIdentifier-name"></a>
The name of the custom data identifier. It can't be the same as the name of a managed data identifier.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** regex **   <a name="BedrockAgentCore-Type-CustomDataIdentifier-regex"></a>
The regular expression that matches the data to mask. Lookahead and lookbehind aren't supported.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 200.
Required: Yes

## See Also
<a name="API_CustomDataIdentifier_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/CustomDataIdentifier)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/CustomDataIdentifier)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/CustomDataIdentifier)
