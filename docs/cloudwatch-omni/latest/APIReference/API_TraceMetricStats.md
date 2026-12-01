---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_TraceMetricStats.html
---

# TraceMetricStats

A per-case metric, with its statistics across the cases with spans.

## Contents
<a name="API_TraceMetricStats_Contents"></a>

 ** count **   <a name="cloudwatchomni-Type-TraceMetricStats-count"></a>
The number of cases with spans that had a value. The statistics are computed over these cases.
Type: Integer
Valid Range: Minimum value of 0.
Required: Yes

 ** name **   <a name="cloudwatchomni-Type-TraceMetricStats-name"></a>
The metric these statistics are for.
Type: String
Valid Values: `MODEL_CALLS | TOOL_CALLS | INPUT_TOKENS | OUTPUT_TOKENS | TURN_LATENCY_MS | FAILED`
Required: Yes

 ** version **   <a name="cloudwatchomni-Type-TraceMetricStats-version"></a>
The version of the metric's definition. Two runs' stats are comparable only at equal versions.
Type: Integer
Valid Range: Minimum value of 1.
Required: Yes

 ** mean **   <a name="cloudwatchomni-Type-TraceMetricStats-mean"></a>
The mean across the cases. Absent when count is 0.
Type: Double
Required: No

 ** p50 **   <a name="cloudwatchomni-Type-TraceMetricStats-p50"></a>
The median across the cases. Absent when count is 0.
Type: Double
Required: No

 ** p90 **   <a name="cloudwatchomni-Type-TraceMetricStats-p90"></a>
The 90th percentile across the cases. Absent when count is 0.
Type: Double
Required: No

## See Also
<a name="API_TraceMetricStats_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/TraceMetricStats)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/TraceMetricStats)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/TraceMetricStats)
