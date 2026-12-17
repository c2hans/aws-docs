---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_TraceGenerationRecord.html
---

# TraceGenerationRecord

The trace source a dataset generation was started with.

## Contents
<a name="API_TraceGenerationRecord_Contents"></a>

 ** groundTruth **   <a name="BedrockAgentCore-Type-TraceGenerationRecord-groundTruth"></a>
The reference fields the generation copies into the examples. If the request didn't specify quality filters, the filters the generation applies are returned here.
Type: [GroundTruthConfig](API_GroundTruthConfig.md) object
Required: No

 ** redactionConfiguration **   <a name="BedrockAgentCore-Type-TraceGenerationRecord-redactionConfiguration"></a>
The sensitive data the generation masks in the examples.
Type: [RedactionConfiguration](API_RedactionConfiguration.md) object
Required: No

 ** sampling **   <a name="BedrockAgentCore-Type-TraceGenerationRecord-sampling"></a>
How many scenarios the generation produces.
Type: [GenerationSamplingConfig](API_GenerationSamplingConfig.md) object
Required: No

 ** selection **   <a name="BedrockAgentCore-Type-TraceGenerationRecord-selection"></a>
How the generation chooses sessions. Filters are returned as submitted, with the resolved maximum turn count. Session and trace IDs are returned as counts. If this is absent, the request had no selection.
Type: [GenerationSelectionRecord](API_GenerationSelectionRecord.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** sourceConfig **   <a name="BedrockAgentCore-Type-TraceGenerationRecord-sourceConfig"></a>
Where the generation reads sessions from, including the resolved time window.
Type: [TraceSourceConfig](API_TraceSourceConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_TraceGenerationRecord_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/TraceGenerationRecord)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/TraceGenerationRecord)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/TraceGenerationRecord)
