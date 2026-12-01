---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_GateBound.html
---

# GateBound

The bound a gate's metric must meet. Specify exactly one.

## Contents
<a name="API_GateBound_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** max **   <a name="cloudwatchomni-Type-GateBound-max"></a>
The maximum value of the metric. A finite number from 0 to 1.
Type: Double
Required: No

 ** min **   <a name="cloudwatchomni-Type-GateBound-min"></a>
The minimum value of the metric. A finite number from 0 to 1 for a rate, or from -1e9 to 1e9 for an evaluator average.
Type: Double
Required: No

 ** vsControl **   <a name="cloudwatchomni-Type-GateBound-vsControl"></a>
A bound relative to the control's value of the same metric, both over the cases both runs have: passRate and notScoredRate judged by the rule's criteria on the evaluators both runs have, evaluatorAverage over the cases both runs scored on it. A check with nothing to compare (an evaluator the control doesn't have, or no such cases) is skipped and left out of the checks. Not valid on regressedCases, fixedCases, regressedScores or unpairedCaseRate, which already compare with the control (RULE\_BOUND\_INVALID). Requires a control (RULE\_CONTROL\_REQUIRED).
Type: [ControlBound](API_ControlBound.md) object
Required: No

## See Also
<a name="API_GateBound_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/GateBound)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/GateBound)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/GateBound)
