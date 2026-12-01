---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_RunGate.html
---

# RunGate

A run-level check, made of a metric and the bound it must meet.

## Contents
<a name="API_RunGate_Contents"></a>

 ** metric **   <a name="cloudwatchomni-Type-RunGate-metric"></a>
The metric the gate measures over the run's cases.
Type: [RunMetric](API_RunMetric.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** bound **   <a name="cloudwatchomni-Type-RunGate-bound"></a>
The bound the metric must meet for the gate to hold. Required for every metric except regressedScores, which takes no bound (RULE\_BOUND\_INVALID if it has one, FIELD\_REQUIRED if another metric has none).
Type: [GateBound](API_GateBound.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## See Also
<a name="API_RunGate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/RunGate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/RunGate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/RunGate)
