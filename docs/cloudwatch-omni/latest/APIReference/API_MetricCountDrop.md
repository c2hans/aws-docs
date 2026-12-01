---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_MetricCountDrop.html
---

# MetricCountDrop

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

A metric whose event volume fell away. The observed and expected volume are in `measurement`; these are the fields specific to how the drop was judged.

## Contents
<a name="API_MetricCountDrop_Contents"></a>

 ** tailProbability **   <a name="cloudwatchomni-Type-MetricCountDrop-tailProbability"></a>
Probability of seeing this many zero buckets under the learned zero rate.
Type: Double
Valid Range: Minimum value of 0. Maximum value of 1.
Required: No

 ** zeroCount **   <a name="cloudwatchomni-Type-MetricCountDrop-zeroCount"></a>
Buckets in the examined window that reported exactly zero, out of `measurement.sampleCount`.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

## See Also
<a name="API_MetricCountDrop_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/MetricCountDrop)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/MetricCountDrop)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/MetricCountDrop)
