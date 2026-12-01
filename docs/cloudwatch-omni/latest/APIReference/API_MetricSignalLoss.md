---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_MetricSignalLoss.html
---

# MetricSignalLoss

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

A metric that stopped reporting.

## Contents
<a name="API_MetricSignalLoss_Contents"></a>

 ** lastReportedAt **   <a name="cloudwatchomni-Type-MetricSignalLoss-lastReportedAt"></a>
When the metric last reported a value.
Type: Timestamp
Required: No

 ** lastValue **   <a name="cloudwatchomni-Type-MetricSignalLoss-lastValue"></a>
The last value reported before the gap.
Type: Double
Required: No

 ** missingMinutes **   <a name="cloudwatchomni-Type-MetricSignalLoss-missingMinutes"></a>
Minutes with no data as of this occurrence.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

## See Also
<a name="API_MetricSignalLoss_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/MetricSignalLoss)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/MetricSignalLoss)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/MetricSignalLoss)
