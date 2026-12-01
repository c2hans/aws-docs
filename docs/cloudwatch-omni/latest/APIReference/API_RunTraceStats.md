---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_RunTraceStats.html
---

# RunTraceStats

Statistics from the agent's spans for a run's cases, read after the run ended.

Informational only; it is never used for the verdict or for access control. Only spans from the service of the experiment's target are read, and for reported runs, only from its environment.

## Contents
<a name="API_RunTraceStats_Contents"></a>

 ** status **   <a name="cloudwatchomni-Type-RunTraceStats-status"></a>
The status of the stats. PENDING from the end of the run until they are computed, usually a minute or two and up to about 15 minutes while the run's spans are still arriving.
Type: String
Valid Values: `PENDING | AVAILABLE | UNAVAILABLE`
Required: Yes

 ** attributes **   <a name="cloudwatchomni-Type-RunTraceStats-attributes"></a>
The values each span attribute took across the cases with spans, up to 20 attributes.
Type: Array of [TraceAttributeStats](API_TraceAttributeStats.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: No

 ** casesRead **   <a name="cloudwatchomni-Type-RunTraceStats-casesRead"></a>
The number of cases with a traced turn that were read. All such cases, up to 1,000; beyond that, the 1,000 whose caseId has the smallest SHA-256 hash, or fewer when their turns exceed 10,000 traces.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 1000.
Required: No

 ** casesWithSpans **   <a name="cloudwatchomni-Type-RunTraceStats-casesWithSpans"></a>
The number of cases read that had at least one of the agent's spans. Every value in attributes and metrics is computed over these cases.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 1000.
Required: No

 ** computedAt **   <a name="cloudwatchomni-Type-RunTraceStats-computedAt"></a>
The time when the stats were computed.
Type: Timestamp
Required: No

 ** metrics **   <a name="cloudwatchomni-Type-RunTraceStats-metrics"></a>
Per-case metrics, with their statistics across the cases with spans, up to 20 metrics.
Type: Array of [TraceMetricStats](API_TraceMetricStats.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: No

 ** sampled **   <a name="cloudwatchomni-Type-RunTraceStats-sampled"></a>
Whether the run had more cases with a traced turn than casesRead.
Type: Boolean
Required: No

 ** statusReason **   <a name="cloudwatchomni-Type-RunTraceStats-statusReason"></a>
Why the stats are UNAVAILABLE. Absent otherwise.
Type: String
Valid Values: `NO_TRACES | SPANS_NOT_FOUND | ACCESS_DENIED | SCAN_LIMIT | QUERY_FAILED | INTERNAL_ERROR`
Required: No

## See Also
<a name="API_RunTraceStats_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/RunTraceStats)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/RunTraceStats)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/RunTraceStats)
