---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_RunMetric.html
---

# RunMetric

A metric that a gate measures over the run's cases.

## Contents
<a name="API_RunMetric_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** evaluatorAverage **   <a name="cloudwatchomni-Type-RunMetric-evaluatorAverage"></a>
The average score of a numeric evaluator. Higher is better, so the gate takes min, unless the evaluator's scoreDirection is LOWER\_IS\_BETTER, when it takes max.
Type: [EvaluatorRef](API_EvaluatorRef.md) object
Required: No

 ** fixedCases **   <a name="cloudwatchomni-Type-RunMetric-fixedCases"></a>
The cases that fail on the control and pass on the target, of the cases both runs have, each judged on both sides by the rule's criteria on the evaluators both runs have. Higher is better. Requires a control (RULE\_CONTROL\_REQUIRED).
Type: Structure
Required: No

 ** notScoredRate **   <a name="cloudwatchomni-Type-RunMetric-notScoredRate"></a>
The share of cases with no score. Lower is better. When no min or max gate names this metric, a max of 0.05 applies; a vsControl gate on it does not replace that default.
Type: Structure
Required: No

 ** passRate **   <a name="cloudwatchomni-Type-RunMetric-passRate"></a>
The share of cases that pass. Higher is better.
Type: Structure
Required: No

 ** regressedCases **   <a name="cloudwatchomni-Type-RunMetric-regressedCases"></a>
The cases that pass on the control and fail on the target, of the cases both runs have, each judged on both sides by the rule's criteria on the evaluators both runs have. Lower is better. Requires a control (RULE\_CONTROL\_REQUIRED).
Type: Structure
Required: No

 ** regressedScores **   <a name="cloudwatchomni-Type-RunMetric-regressedScores"></a>
Fails the run when, for any case that both runs scored, on any evaluator that both runs have, the target scored worse than the control: lower, or higher for an evaluator whose scoreDirection is LOWER\_IS\_BETTER on the target run. Requires a control (RULE\_CONTROL\_REQUIRED). Takes no bound.
Type: Structure
Required: No

 ** unpairedCaseRate **   <a name="cloudwatchomni-Type-RunMetric-unpairedCaseRate"></a>
The share of cases that are not judged on both the target and the control. Lower is better. Requires a control (RULE\_CONTROL\_REQUIRED). Checked only when the rule has a gate on it: comparing with a control adds no gate.
Type: Structure
Required: No

## See Also
<a name="API_RunMetric_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/RunMetric)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/RunMetric)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/RunMetric)
