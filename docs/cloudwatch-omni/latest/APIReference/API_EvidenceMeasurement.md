---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_EvidenceMeasurement.html
---

# EvidenceMeasurement

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

What was measured in an evidence window, and how it compared to the expectation learned for it.

## Contents
<a name="API_EvidenceMeasurement_Contents"></a>

 ** baselineIsNew **   <a name="cloudwatchomni-Type-EvidenceMeasurement-baselineIsNew"></a>
True when the expectation came from a newly learned, still-thin baseline, so the comparison is less reliable than usual.
Type: Boolean
Required: No

 ** currentValue **   <a name="cloudwatchomni-Type-EvidenceMeasurement-currentValue"></a>
The value observed in this window.
Type: Double
Required: No

 ** expectedLower **   <a name="cloudwatchomni-Type-EvidenceMeasurement-expectedLower"></a>
Lower bound of the expected range. Absent when the detector produces a point prediction instead, or bounds only the other side.
Type: Double
Required: No

 ** expectedUpper **   <a name="cloudwatchomni-Type-EvidenceMeasurement-expectedUpper"></a>
Upper bound of the expected range. Absent when the detector produces a point prediction instead, or bounds only the other side.
Type: Double
Required: No

 ** expectedValue **   <a name="cloudwatchomni-Type-EvidenceMeasurement-expectedValue"></a>
The point prediction. Absent when the detector produces a band instead.
Type: Double
Required: No

 ** periodMinutes **   <a name="cloudwatchomni-Type-EvidenceMeasurement-periodMinutes"></a>
Minutes the figures cover: the aggregation bucket width on most detectors, and the elapsed span of the episode so far on detectors that report running totals.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** quantity **   <a name="cloudwatchomni-Type-EvidenceMeasurement-quantity"></a>
What was measured. Absent on a metric anomaly, where the anomaly itself already names the metric.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** sampleCount **   <a name="cloudwatchomni-Type-EvidenceMeasurement-sampleCount"></a>
How many units the figures were computed over — calls for an error rate, turns for a per-turn quantity, events for a log count, buckets for a volume drop. A rate alone cannot distinguish 5 failures in 20 calls from 5 in 20,000.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** statistic **   <a name="cloudwatchomni-Type-EvidenceMeasurement-statistic"></a>
How the quantity was aggregated, as a CloudWatch statistic name — "Sum", "Average", "Maximum", "Minimum", "SampleCount" or a percentile. Absent when nothing aggregated the figure in CloudWatch's sense, as on a derived error rate or request rate.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** threshold **   <a name="cloudwatchomni-Type-EvidenceMeasurement-threshold"></a>
The value the comparison had to cross for this detector to fire, in the same unit as currentValue. Distinct from expectedLower and expectedUpper, which describe the learned normal range: a detector can fire on a boundary it chose rather than on the edge of that range. Absent whenever the band itself was the boundary, which is every anomaly but a trace one today.
Type: Double
Required: No

 ** transform **   <a name="cloudwatchomni-Type-EvidenceMeasurement-transform"></a>
Transform applied before comparison. Absent when the raw value was compared.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Required: No

 ** unit **   <a name="cloudwatchomni-Type-EvidenceMeasurement-unit"></a>
Unit of currentValue, expectedValue, expectedLower and expectedUpper. On a metric anomaly this is the unit CloudWatch published the metric as, so it is absent when the metric was published without one, and on a counted statistic, which has no unit.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Required: No

## See Also
<a name="API_EvidenceMeasurement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/EvidenceMeasurement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/EvidenceMeasurement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/EvidenceMeasurement)
