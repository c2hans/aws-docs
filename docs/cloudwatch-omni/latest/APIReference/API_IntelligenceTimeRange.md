---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_IntelligenceTimeRange.html
---

# IntelligenceTimeRange

This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change.

Time range used to scope anomaly and observation queries. The server validates that end is not before start; a ValidationException is returned if both are provided and end < start.

## Contents
<a name="API_IntelligenceTimeRange_Contents"></a>

 ** end **   <a name="cloudwatchomni-Type-IntelligenceTimeRange-end"></a>
The inclusive end of the range.
Type: Timestamp
Required: No

 ** start **   <a name="cloudwatchomni-Type-IntelligenceTimeRange-start"></a>
The inclusive start of the range.
Type: Timestamp
Required: No

## See Also
<a name="API_IntelligenceTimeRange_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/IntelligenceTimeRange)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/IntelligenceTimeRange)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/IntelligenceTimeRange)
