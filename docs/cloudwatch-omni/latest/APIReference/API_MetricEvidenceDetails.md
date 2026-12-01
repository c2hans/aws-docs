---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_MetricEvidenceDetails.html
---

# MetricEvidenceDetails

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

Fields specific to a metric anomaly's evidence window. At most one member is present, matching the family of detector that raised the occurrence; a plain deviation carries none of them and relies on `measurement` alone.

## Contents
<a name="API_MetricEvidenceDetails_Contents"></a>

 ** countDrop **   <a name="cloudwatchomni-Type-MetricEvidenceDetails-countDrop"></a>
Present when the metric's event volume fell away.
Type: [MetricCountDrop](API_MetricCountDrop.md) object
Required: No

 ** signalLoss **   <a name="cloudwatchomni-Type-MetricEvidenceDetails-signalLoss"></a>
Present when the metric stopped reporting.
Type: [MetricSignalLoss](API_MetricSignalLoss.md) object
Required: No

 ** signalOnset **   <a name="cloudwatchomni-Type-MetricEvidenceDetails-signalOnset"></a>
Present when the metric resumed reporting after an absence.
Type: [MetricSignalOnset](API_MetricSignalOnset.md) object
Required: No

## See Also
<a name="API_MetricEvidenceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/MetricEvidenceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/MetricEvidenceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/MetricEvidenceDetails)
