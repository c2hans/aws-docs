---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GroundTruthConfig.html
---

# GroundTruthConfig

Reference fields to copy from the sessions into the generated examples.

## Contents
<a name="API_GroundTruthConfig_Contents"></a>

 ** fields **   <a name="BedrockAgentCore-Type-GroundTruthConfig-fields"></a>
The reference fields to copy. Values are copied from the session as observed, not generated.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 2 items.
Valid Values: `expected_response | expected_trajectory`
Required: Yes

 ** qualityFilters **   <a name="BedrockAgentCore-Type-GroundTruthConfig-qualityFilters"></a>
Evaluator conditions that a selected session must also meet to have reference fields copied. If you don't specify these, the generation uses the evaluator filters from `selection`. If the selection names sessions and traces by ID, every selected session gets reference fields. Specify an empty list to give every selected session reference fields. You can't specify quality filters with a `cloudWatchLogs` source.
Type: Array of [EvaluatorFilter](API_EvaluatorFilter.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

## See Also
<a name="API_GroundTruthConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GroundTruthConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GroundTruthConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GroundTruthConfig)
