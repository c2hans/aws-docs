---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GenerationFilters.html
---

# GenerationFilters

Conditions that a session must meet to be selected. A session must meet every condition you specify. Attribute and turn count filters work with any source. Evaluator filters need a source that has evaluation results.

## Contents
<a name="API_GenerationFilters_Contents"></a>

 ** attributeFilters **   <a name="BedrockAgentCore-Type-GenerationFilters-attributeFilters"></a>
Attribute conditions, up to 5. A session must meet all of them. An attribute on a span matches when any span in the session meets the condition.
Type: Array of [GenerationAttributeFilter](API_GenerationAttributeFilter.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

 ** evaluatorFilters **   <a name="BedrockAgentCore-Type-GenerationFilters-evaluatorFilters"></a>
Conditions on evaluation results, up to 10. A session must meet all of them. You can use these only with an `onlineEvaluation` or `batchEvaluation` source. A `cloudWatchLogs` source has no evaluation results.
Type: Array of [EvaluatorFilter](API_EvaluatorFilter.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

 ** turnCount **   <a name="BedrockAgentCore-Type-GenerationFilters-turnCount"></a>
The range of turns a session can have. For example, set `max` to 1 for single-turn sessions only, or `min` to 2 for multi-turn sessions only. Sessions with more than 100 turns are never selected.
Type: [TurnCountRange](API_TurnCountRange.md) object
Required: No

## See Also
<a name="API_GenerationFilters_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GenerationFilters)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GenerationFilters)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GenerationFilters)
