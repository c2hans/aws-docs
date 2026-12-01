---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_Anomaly.html
---

# Anomaly

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

An anomaly detected for a monitored service.

## Contents
<a name="API_Anomaly_Contents"></a>

 ** anomalyId **   <a name="cloudwatchomni-Type-Anomaly-anomalyId"></a>
The unique identifier of the anomaly episode.
Type: String
Length Constraints: Fixed length of 64.
Pattern: `[0-9a-f]{64}`
Required: Yes

 ** service **   <a name="cloudwatchomni-Type-Anomaly-service"></a>
The monitored service the anomaly was detected on.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** signalType **   <a name="cloudwatchomni-Type-Anomaly-signalType"></a>
The kind of telemetry signal the anomaly was detected in.
Type: String
Valid Values: `logs | metrics | traces`
Required: Yes

 ** anomalyType **   <a name="cloudwatchomni-Type-Anomaly-anomalyType"></a>
The analyzer-specific classification of what kind of anomaly this is.
Type: String
Required: No

 ** cloudProvider **   <a name="cloudwatchomni-Type-Anomaly-cloudProvider"></a>
Cloud provider from the topology node identity (e.g. "aws", "azure").
Type: String
Required: No

 ** description **   <a name="cloudwatchomni-Type-Anomaly-description"></a>
A human-readable description of the detected behavior. Sensitive customer content.
Type: String
Required: No

 ** details **   <a name="cloudwatchomni-Type-Anomaly-details"></a>
Arbitrary key-value details. Nested values are flattened to strings. Sensitive customer content.
Type: String to string map
Required: No

 ** evidenceSamples **   <a name="cloudwatchomni-Type-Anomaly-evidenceSamples"></a>
Up to 100 timestamped per-occurrence samples.
Type: Array of [Evidence](API_Evidence.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** firstSeenAt **   <a name="cloudwatchomni-Type-Anomaly-firstSeenAt"></a>
Timestamp of the first occurrence in this episode, serialized as epoch seconds.
Type: Timestamp
Required: No

 ** lastSeenAt **   <a name="cloudwatchomni-Type-Anomaly-lastSeenAt"></a>
Timestamp of the most recent occurrence in this episode, serialized as epoch seconds.
Type: Timestamp
Required: No

 ** nodeId **   <a name="cloudwatchomni-Type-Anomaly-nodeId"></a>
Topology graph node ID resolved at write time. Absent when the topology resolver could not match the service to a graph node.
Type: String
Required: No

 ** nodeType **   <a name="cloudwatchomni-Type-Anomaly-nodeType"></a>
Whether the node is a service, a resource, or a remote service.
Type: String
Valid Values: `SERVICE | RESOURCE | REMOTE_SERVICE`
Required: No

 ** occurrenceCount **   <a name="cloudwatchomni-Type-Anomaly-occurrenceCount"></a>
Total occurrences merged into this anomaly episode.
Type: Integer
Required: No

 ** severity **   <a name="cloudwatchomni-Type-Anomaly-severity"></a>
The severity of the anomaly as most recently evaluated.
Type: String
Valid Values: `info | low | medium | high | critical`
Required: No

 ** sourceAccountId **   <a name="cloudwatchomni-Type-Anomaly-sourceAccountId"></a>
Account that produced the signal (may differ from owner for centralized monitoring).
Type: String
Required: No

 ** sourceRegion **   <a name="cloudwatchomni-Type-Anomaly-sourceRegion"></a>
Region where the source signal was produced.
Type: String
Required: No

 ** title **   <a name="cloudwatchomni-Type-Anomaly-title"></a>
Short human-readable label assigned by the analyzer. Sensitive customer content.
Type: String
Required: No

## See Also
<a name="API_Anomaly_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/Anomaly)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/Anomaly)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/Anomaly)
