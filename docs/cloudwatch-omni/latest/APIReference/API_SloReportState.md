---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloReportState.html
---

# SloReportState

The current state of an SLO, without the measurement at its last change.

## Contents
<a name="API_SloReportState_Contents"></a>

 ** value **   <a name="cloudwatchomni-Type-SloReportState-value"></a>
The current state of the SLO.
Type: String
Valid Values: `OK | WARNING | CRITICAL | NODATA`
Required: Yes

 ** noDataReason **   <a name="cloudwatchomni-Type-SloReportState-noDataReason"></a>
Why the SLO cannot be measured. Set only when the state is NODATA.
Type: String
Required: No

 ** transitionedAt **   <a name="cloudwatchomni-Type-SloReportState-transitionedAt"></a>
When the state last changed. Absent when the SLO has not been evaluated yet.
Type: Timestamp
Required: No

## See Also
<a name="API_SloReportState_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloReportState)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloReportState)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloReportState)
