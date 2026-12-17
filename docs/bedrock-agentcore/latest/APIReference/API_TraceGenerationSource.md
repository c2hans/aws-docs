---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_TraceGenerationSource.html
---

# TraceGenerationSource

Settings for generating examples from your agent's traces.

## Contents
<a name="API_TraceGenerationSource_Contents"></a>

 ** sourceConfig **   <a name="BedrockAgentCore-Type-TraceGenerationSource-sourceConfig"></a>
Where to read the sessions from.
Type: [TraceSourceConfig](API_TraceSourceConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** groundTruth **   <a name="BedrockAgentCore-Type-TraceGenerationSource-groundTruth"></a>
Reference fields to copy from the sessions into the examples. If you don't specify this, the examples have no reference fields.
Type: [GroundTruthConfig](API_GroundTruthConfig.md) object
Required: No

 ** redactionConfiguration **   <a name="BedrockAgentCore-Type-TraceGenerationSource-redactionConfiguration"></a>
Sensitive data to mask in the examples. If you don't specify this, nothing is redacted.
Type: [RedactionConfiguration](API_RedactionConfiguration.md) object
Required: No

 ** sampling **   <a name="BedrockAgentCore-Type-TraceGenerationSource-sampling"></a>
How many scenarios to generate from the selected sessions.
Type: [GenerationSamplingConfig](API_GenerationSamplingConfig.md) object
Required: No

 ** selection **   <a name="BedrockAgentCore-Type-TraceGenerationSource-selection"></a>
How to choose sessions from the source. If you don't specify a selection, the generation uses every session in the source and time window that has at most 100 turns.
Type: [GenerationSelection](API_GenerationSelection.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_TraceGenerationSource_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/TraceGenerationSource)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/TraceGenerationSource)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/TraceGenerationSource)
