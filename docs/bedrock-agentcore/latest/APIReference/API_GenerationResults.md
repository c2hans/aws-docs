---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_GenerationResults.html
---

# GenerationResults

Counts of the sessions, scenarios and examples a dataset generation has processed.

## Contents
<a name="API_GenerationResults_Contents"></a>

 ** examplesWithGroundTruth **   <a name="BedrockAgentCore-Type-GenerationResults-examplesWithGroundTruth"></a>
The number of added examples that have reference fields.
Type: Integer
Required: No

 ** examplesWritten **   <a name="BedrockAgentCore-Type-GenerationResults-examplesWritten"></a>
The number of examples added to the dataset's draft.
Type: Integer
Required: No

 ** scenariosDeduplicated **   <a name="BedrockAgentCore-Type-GenerationResults-scenariosDeduplicated"></a>
The number of scenarios left out as duplicates, of each other or of examples already in the draft.
Type: Integer
Required: No

 ** scenariosGenerated **   <a name="BedrockAgentCore-Type-GenerationResults-scenariosGenerated"></a>
The number of scenarios generated.
Type: Integer
Required: No

 ** sessionsFailed **   <a name="BedrockAgentCore-Type-GenerationResults-sessionsFailed"></a>
The number of sessions dropped because of an error. See `errorDetails` for the errors.
Type: Integer
Required: No

 ** sessionsMatched **   <a name="BedrockAgentCore-Type-GenerationResults-sessionsMatched"></a>
The number of sessions that matched the filters or were named in the request, before sampling. This includes sessions that later failed.
Type: Integer
Required: No

 ** sessionsSelected **   <a name="BedrockAgentCore-Type-GenerationResults-sessionsSelected"></a>
The number of sessions left after sampling.
Type: Integer
Required: No

 ** sessionsUnscored **   <a name="BedrockAgentCore-Type-GenerationResults-sessionsUnscored"></a>
The number of sessions left out because an evaluator filter had no result to compare, either because the session wasn't evaluated yet or because the evaluation failed.
Type: Integer
Required: No

## See Also
<a name="API_GenerationResults_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/GenerationResults)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/GenerationResults)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/GenerationResults)
