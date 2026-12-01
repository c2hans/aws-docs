---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloBurnRateCondition.html
---

# SloBurnRateCondition

A burn-rate condition. With a single window, the burn rate over windowMinutes is compared with the thresholds. With a short window as well, the lower of the two burn rates is compared, so the alert fires only when both windows breach. At least one threshold is required; each is breached at or above its value. CRITICAL takes precedence over WARNING.

## Contents
<a name="API_SloBurnRateCondition_Contents"></a>

 ** windowMinutes **   <a name="cloudwatchomni-Type-SloBurnRateCondition-windowMinutes"></a>
The burn-rate window in multiples of 5 minutes, from 5 through 10080 (7 days).
Type: Integer
Valid Range: Minimum value of 5. Maximum value of 10080.
Required: Yes

 ** criticalThreshold **   <a name="cloudwatchomni-Type-SloBurnRateCondition-criticalThreshold"></a>
The alert is CRITICAL when the burn rate reaches or exceeds this multiple of the sustainable rate. Greater than 0, and greater than warningThreshold when both are set.
Type: Double
Required: No

 ** shortWindowMinutes **   <a name="cloudwatchomni-Type-SloBurnRateCondition-shortWindowMinutes"></a>
The short window of a pair, in multiples of 5 minutes from 5 through 10080 and shorter than windowMinutes. Omit for a single window. Recommended pairs are 60/5, 360/30, 1440/60 and 4320/360.
Type: Integer
Valid Range: Minimum value of 5. Maximum value of 10080.
Required: No

 ** warningThreshold **   <a name="cloudwatchomni-Type-SloBurnRateCondition-warningThreshold"></a>
The alert is WARNING when the burn rate reaches or exceeds this multiple of the sustainable rate. Greater than 0.
Type: Double
Required: No

## See Also
<a name="API_SloBurnRateCondition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloBurnRateCondition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloBurnRateCondition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloBurnRateCondition)
