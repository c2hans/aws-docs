---
source_url: https://docs.aws.amazon.com/bedrock-agentcore/latest/APIReference/API_EvaluatorFilter.html
---

# EvaluatorFilter

A condition on a session's evaluation result.

## Contents
<a name="API_EvaluatorFilter_Contents"></a>

 ** evaluatorId **   <a name="BedrockAgentCore-Type-EvaluatorFilter-evaluatorId"></a>
The unique identifier of the evaluator whose result to compare.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 111.
Pattern: `(Builtin\.[a-zA-Z0-9._-]+|ThirdParty\.[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+|[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10})`
Required: Yes

 ** operator **   <a name="BedrockAgentCore-Type-EvaluatorFilter-operator"></a>
How to compare the evaluation result with `value`.
Type: String
Valid Values: `Equals | NotEquals | GreaterThan | LessThan | GreaterThanOrEqual | LessThanOrEqual | Contains | NotContains`
Required: Yes

 ** value **   <a name="BedrockAgentCore-Type-EvaluatorFilter-value"></a>
The value to compare the evaluation result with. Use `doubleValue` for a score and `stringValue` for a label. `booleanValue` isn't supported.
Type: [GenerationFilterValue](API_GenerationFilterValue.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** aggregation **   <a name="BedrockAgentCore-Type-EvaluatorFilter-aggregation"></a>
How to combine the evaluator's per-trace or per-span results into one result for the session. Required for an evaluator that scores traces or spans. Don't specify it for an evaluator that scores sessions.
Type: String
Valid Values: `Min | Max | Mean | AllMatch | AnyMatch`
Required: No

 ** evaluationDimensionName **   <a name="BedrockAgentCore-Type-EvaluatorFilter-evaluationDimensionName"></a>
The dimension of the evaluator's result to compare. Required for an evaluator that scores more than one dimension. Don't specify it for any other evaluator.
Type: String
Pattern: `[a-zA-Z][a-zA-Z0-9_]{0,47}`
Required: No

## See Also
<a name="API_EvaluatorFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-2024-02-28/EvaluatorFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-2024-02-28/EvaluatorFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-2024-02-28/EvaluatorFilter)
