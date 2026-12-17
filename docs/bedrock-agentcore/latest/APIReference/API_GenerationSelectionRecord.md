---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GenerationSelectionRecord.html
---

# GenerationSelectionRecord

How a dataset generation was asked to choose sessions. Filters are returned as submitted. Session and trace IDs are returned as counts, and the IDs themselves are never returned.

## Contents
<a name="API_GenerationSelectionRecord_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** filters **   <a name="BedrockAgentCore-Type-GenerationSelectionRecord-filters"></a>
The filters the generation was started with.
Type: [GenerationFilters](API_GenerationFilters.md) object
Required: No

 ** identifiers **   <a name="BedrockAgentCore-Type-GenerationSelectionRecord-identifiers"></a>
The number of session and trace IDs the generation was started with.
Type: [GenerationIdentifierCounts](API_GenerationIdentifierCounts.md) object
Required: No

## See Also
<a name="API_GenerationSelectionRecord_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GenerationSelectionRecord)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GenerationSelectionRecord)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GenerationSelectionRecord)
