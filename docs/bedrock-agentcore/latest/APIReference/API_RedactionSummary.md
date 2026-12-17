---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_RedactionSummary.html
---

# RedactionSummary

A summary of what redaction found in a dataset generation. It contains counts only, never the masked data.

## Contents
<a name="API_RedactionSummary_Contents"></a>

 ** findingCounts **   <a name="BedrockAgentCore-Type-RedactionSummary-findingCounts"></a>
The number of matches for each data identifier.
Type: String to integer map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[A-Za-z0-9_-]{1,128}`
Required: No

 ** scenariosScanned **   <a name="BedrockAgentCore-Type-RedactionSummary-scenariosScanned"></a>
The number of scenarios scanned for sensitive data.
Type: Integer
Required: No

## See Also
<a name="API_RedactionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/RedactionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/RedactionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/RedactionSummary)
