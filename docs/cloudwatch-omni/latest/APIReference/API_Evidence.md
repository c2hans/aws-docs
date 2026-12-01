---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_Evidence.html
---

# Evidence

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

A single per-occurrence evidence sample retained for an anomaly episode. Sensitive customer content.

## Contents
<a name="API_Evidence_Contents"></a>

 ** detector **   <a name="cloudwatchomni-Type-Evidence-detector"></a>
The rule that raised this occurrence. May differ between occurrences in the same episode.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** endedAt **   <a name="cloudwatchomni-Type-Evidence-endedAt"></a>
End of the window these figures cover.
Type: Timestamp
Required: No

 ** measurement **   <a name="cloudwatchomni-Type-Evidence-measurement"></a>
What was measured in this window and how it compared to expectation.
Type: [EvidenceMeasurement](API_EvidenceMeasurement.md) object
Required: No

 ** omittedContributors **   <a name="cloudwatchomni-Type-Evidence-omittedContributors"></a>
Contributors with excess beyond those listed in topContributors.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** sampledFraction **   <a name="cloudwatchomni-Type-Evidence-sampledFraction"></a>
The trace sampling rate: the share of the service's calls that its raw spans kept, measured over the last hour against a view that counts every call. When `source` is "raw", this is the lowest share measured against any of the service's views. When `source` names a view, it is the share measured against that view. Absent when the view it is measured against (for raw evidence, every view of the service) counted too few calls in the last hour. Present only on trace evidence.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: No

 ** signalDetails **   <a name="cloudwatchomni-Type-Evidence-signalDetails"></a>
Fields specific to the signal type.
Type: [EvidenceDetails](API_EvidenceDetails.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** source **   <a name="cloudwatchomni-Type-Evidence-source"></a>
What the figures were computed from.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** startedAt **   <a name="cloudwatchomni-Type-Evidence-startedAt"></a>
Start of the window these figures cover.
Type: Timestamp
Required: No

 ** telemetrySamples **   <a name="cloudwatchomni-Type-Evidence-telemetrySamples"></a>
Telemetry recorded in this window. May be absent on older occurrences even when the signal type produces samples, because the total retained per anomaly is bounded and the most recent occurrences are kept.
Type: Array of [TelemetrySample](API_TelemetrySample.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

 ** topContributors **   <a name="cloudwatchomni-Type-Evidence-topContributors"></a>
What accounted for the anomalous excess, by dimension.
Type: Array of [TopContributor](API_TopContributor.md) objects
Array Members: Minimum number of 0 items. Maximum number of 10 items.
Required: No

## See Also
<a name="API_Evidence_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/Evidence)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/Evidence)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/Evidence)
