---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_MetricSignalOnset.html
---

# MetricSignalOnset

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

A metric that started reporting after a period of absence.

## Contents
<a name="API_MetricSignalOnset_Contents"></a>

 ** absentMinutes **   <a name="cloudwatchomni-Type-MetricSignalOnset-absentMinutes"></a>
Minutes the metric was absent before it returned.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** firstValue **   <a name="cloudwatchomni-Type-MetricSignalOnset-firstValue"></a>
The first value reported after the gap.
Type: Double
Required: No

## See Also
<a name="API_MetricSignalOnset_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/MetricSignalOnset)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/MetricSignalOnset)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/MetricSignalOnset)
