---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_DatasetGenerationSummary.html
---

# DatasetGenerationSummary

A summary of a dataset generation. To get its counts and the request it was started with, call `GetDatasetGeneration`.

## Contents
<a name="API_DatasetGenerationSummary_Contents"></a>

 ** createdAt **   <a name="BedrockAgentCore-Type-DatasetGenerationSummary-createdAt"></a>
The time at which the dataset generation started.
Type: Timestamp
Required: Yes

 ** datasetId **   <a name="BedrockAgentCore-Type-DatasetGenerationSummary-datasetId"></a>
The unique identifier of the dataset.
Type: String
Pattern: `[a-zA-Z0-9_-]{1,110}`
Required: Yes

 ** generationId **   <a name="BedrockAgentCore-Type-DatasetGenerationSummary-generationId"></a>
The unique identifier of the dataset generation.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}`
Required: Yes

 ** name **   <a name="BedrockAgentCore-Type-DatasetGenerationSummary-name"></a>
The name of the dataset generation.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9_-]{0,47}`
Required: Yes

 ** scenarioType **   <a name="BedrockAgentCore-Type-DatasetGenerationSummary-scenarioType"></a>
The type of scenario the generation produces.
Type: String
Valid Values: `FIXED | DYNAMIC`
Required: Yes

 ** status **   <a name="BedrockAgentCore-Type-DatasetGenerationSummary-status"></a>
The status of the dataset generation.
Type: String
Valid Values: `IN_PROGRESS | COMPLETED | COMPLETED_WITH_ERRORS | FAILED | DELETING`
Required: Yes

 ** completedAt **   <a name="BedrockAgentCore-Type-DatasetGenerationSummary-completedAt"></a>
The time at which the dataset generation finished. Present only when the generation has finished.
Type: Timestamp
Required: No

 ** description **   <a name="BedrockAgentCore-Type-DatasetGenerationSummary-description"></a>
The description of the dataset generation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 200.
Required: No

## See Also
<a name="API_DatasetGenerationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/DatasetGenerationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/DatasetGenerationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/DatasetGenerationSummary)
