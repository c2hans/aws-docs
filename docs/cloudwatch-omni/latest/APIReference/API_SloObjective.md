---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloObjective.html
---

# SloObjective

The reliability target of an SLO.

## Contents
<a name="API_SloObjective_Contents"></a>

 ** target **   <a name="cloudwatchomni-Type-SloObjective-target"></a>
The target attainment as a percentage, greater than 0 and less than 100, with at most three decimal places. For example, 99.9.
Type: Double
Required: Yes

 ** timeWindow **   <a name="cloudwatchomni-Type-SloObjective-timeWindow"></a>
The window the target is measured over. Together with the target it defines the error budget.
Type: [SloTimeWindow](API_SloTimeWindow.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** warningBudgetConsumedRatio **   <a name="cloudwatchomni-Type-SloObjective-warningBudgetConsumedRatio"></a>
The share of the error budget consumed at which the SLO enters the WARNING state, greater than 0 and less than 1. There is no default: when absent, the SLO is never WARNING.
Type: Double
Required: No

## See Also
<a name="API_SloObjective_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloObjective)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloObjective)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloObjective)
