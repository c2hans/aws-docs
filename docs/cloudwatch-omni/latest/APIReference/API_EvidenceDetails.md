---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_EvidenceDetails.html
---

# EvidenceDetails

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

Fields specific to the signal type an evidence window was recorded for.

## Contents
<a name="API_EvidenceDetails_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** log **   <a name="cloudwatchomni-Type-EvidenceDetails-log"></a>
This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.
Fields specific to a log anomaly's evidence window.
Type: [LogEvidenceDetails](API_LogEvidenceDetails.md) object
Required: No

 ** metric **   <a name="cloudwatchomni-Type-EvidenceDetails-metric"></a>
This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.
Fields specific to a metric anomaly's evidence window. At most one member is present, matching the family of detector that raised the occurrence; a plain deviation carries none of them and relies on `measurement` alone.
Type: [MetricEvidenceDetails](API_MetricEvidenceDetails.md) object
Required: No

 ** trace **   <a name="cloudwatchomni-Type-EvidenceDetails-trace"></a>
This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.
Fields specific to a trace anomaly's evidence window.
Type: [TraceEvidenceDetails](API_TraceEvidenceDetails.md) object
Required: No

## See Also
<a name="API_EvidenceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/EvidenceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/EvidenceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/EvidenceDetails)
