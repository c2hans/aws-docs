---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SliPeriodCondition.html
---

# SliPeriodCondition

The comparison that judges one period of a time-slice SLI.

## Contents
<a name="API_SliPeriodCondition_Contents"></a>

 ** comparator **   <a name="cloudwatchomni-Type-SliPeriodCondition-comparator"></a>
The comparison applied to the period's value.
Type: String
Valid Values: `GT | LT | GTE | LTE`
Required: Yes

 ** threshold **   <a name="cloudwatchomni-Type-SliPeriodCondition-threshold"></a>
The value the period's result is compared against.
Type: Double
Required: Yes

## See Also
<a name="API_SliPeriodCondition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SliPeriodCondition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SliPeriodCondition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SliPeriodCondition)
