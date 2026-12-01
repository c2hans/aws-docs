---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_TelemetrySample.html
---

# TelemetrySample

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

One sample from a telemetry stream attached to an anomaly.

For a log anomaly this is a real log line of the matched pattern. The structure is reused for other anomaly sample types; when a sample type records its own time it populates `recordedAt`, and when it does not (log lines today) the member is absent.

## Contents
<a name="API_TelemetrySample_Contents"></a>

 ** message **   <a name="cloudwatchomni-Type-TelemetrySample-message"></a>
The sample text, as it was recorded.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1500.
Required: Yes

 ** recordedAt **   <a name="cloudwatchomni-Type-TelemetrySample-recordedAt"></a>
Time the sample was recorded. Absent for log samples — the service does not store a per-line time, so the member is omitted. Present when a sample type records one.
Type: Timestamp
Required: No

## See Also
<a name="API_TelemetrySample_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/TelemetrySample)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/TelemetrySample)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/TelemetrySample)
