---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GenerationSelection.html
---

# GenerationSelection

How a dataset generation chooses sessions. Specify exactly one: filters, to have AgentCore find matching sessions, or identifiers, to name the sessions and traces yourself. Sessions and traces you name aren't filtered further.

## Contents
<a name="API_GenerationSelection_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** filters **   <a name="BedrockAgentCore-Type-GenerationSelection-filters"></a>
Conditions that a session must meet to be selected.
Type: [GenerationFilters](API_GenerationFilters.md) object
Required: No

 ** identifiers **   <a name="BedrockAgentCore-Type-GenerationSelection-identifiers"></a>
The sessions and traces to use.
Type: [GenerationIdentifiers](API_GenerationIdentifiers.md) object
Required: No

## See Also
<a name="API_GenerationSelection_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GenerationSelection)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GenerationSelection)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GenerationSelection)
