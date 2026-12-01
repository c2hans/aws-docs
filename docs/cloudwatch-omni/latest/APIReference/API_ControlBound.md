---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_ControlBound.html
---

# ControlBound

How much worse than the control a metric may be, or how much better it must be.

## Contents
<a name="API_ControlBound_Contents"></a>

 ** minDelta **   <a name="cloudwatchomni-Type-ControlBound-minDelta"></a>
The least acceptable change, where positive is always better. For example, -0.02 allows at most 0.02 worse, 0 requires no worse, and 0.01 requires at least 0.01 better.
Type: Double
Required: Yes

 ** mode **   <a name="cloudwatchomni-Type-ControlBound-mode"></a>
Whether minDelta is an absolute change or a change relative to the control's value.
Type: String
Valid Values: `ABSOLUTE | RATIO`
Required: Yes

## See Also
<a name="API_ControlBound_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/ControlBound)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/ControlBound)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/ControlBound)
