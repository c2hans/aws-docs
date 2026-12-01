---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_VerdictCheck.html
---

# VerdictCheck

The result of checking one of the rule's gates when the run ended.

## Contents
<a name="API_VerdictCheck_Contents"></a>

 ** decisive **   <a name="cloudwatchomni-Type-VerdictCheck-decisive"></a>
Whether this check decided a FAILED verdict.
Type: Boolean
Required: Yes

 ** metric **   <a name="cloudwatchomni-Type-VerdictCheck-metric"></a>
The gate's metric.
Type: [RunMetric](API_RunMetric.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** passed **   <a name="cloudwatchomni-Type-VerdictCheck-passed"></a>
Whether the gate held.
Type: Boolean
Required: Yes

 ** bound **   <a name="cloudwatchomni-Type-VerdictCheck-bound"></a>
The gate's bound. Absent for regressedScores, which takes none.
Type: [GateBound](API_GateBound.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** controlObserved **   <a name="cloudwatchomni-Type-VerdictCheck-controlObserved"></a>
The control's value of the metric. Present for vsControl checks.
Type: Double
Required: No

 ** delta **   <a name="cloudwatchomni-Type-VerdictCheck-delta"></a>
The change from the control, in the bound's mode, signed so that positive is better. Absent when the change is not finite, such as in RATIO mode against a control value of 0.
Type: Double
Required: No

 ** observed **   <a name="cloudwatchomni-Type-VerdictCheck-observed"></a>
The metric's value for this run.
Type: Double
Required: No

 ** observedByEvaluator **   <a name="cloudwatchomni-Type-VerdictCheck-observedByEvaluator"></a>
The regressed scores for each evaluator: one entry for each evaluator both runs have on which the target scored at least one case worse than the control. Present only on a regressedScores check, where it's empty when nothing regressed.
Type: Array of [EvaluatorCount](API_EvaluatorCount.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: No

## See Also
<a name="API_VerdictCheck_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/VerdictCheck)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/VerdictCheck)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/VerdictCheck)
