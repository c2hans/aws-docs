---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloStateInfo.html
---

# SloStateInfo

The current state of an SLO, with the measurement taken when the state last changed.

## Contents
<a name="API_SloStateInfo_Contents"></a>

 ** value **   <a name="cloudwatchomni-Type-SloStateInfo-value"></a>
The current state of the SLO.
Type: String
Valid Values: `OK | WARNING | CRITICAL | NODATA`
Required: Yes

 ** noDataReason **   <a name="cloudwatchomni-Type-SloStateInfo-noDataReason"></a>
Why the SLO cannot be measured. Set only when the state is NODATA.
Type: String
Required: No

 ** stateTransitionMeasurement **   <a name="cloudwatchomni-Type-SloStateInfo-stateTransitionMeasurement"></a>
The measurement at the time the state last changed. Not a live figure.
Type: [SloStateTransitionMeasurement](API_SloStateTransitionMeasurement.md) object
Required: No

 ** transitionedAt **   <a name="cloudwatchomni-Type-SloStateInfo-transitionedAt"></a>
When the state last changed.
Type: Timestamp
Required: No

## See Also
<a name="API_SloStateInfo_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloStateInfo)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloStateInfo)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloStateInfo)
