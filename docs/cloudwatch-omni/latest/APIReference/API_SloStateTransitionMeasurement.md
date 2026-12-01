---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloStateTransitionMeasurement.html
---

# SloStateTransitionMeasurement

The attainment and error budget of an SLO at the time its state last changed.

## Contents
<a name="API_SloStateTransitionMeasurement_Contents"></a>

 ** attainment **   <a name="cloudwatchomni-Type-SloStateTransitionMeasurement-attainment"></a>
The percentage of good events or good periods over the window, from 0 to 100.
Type: Double
Required: No

 ** errorBudget **   <a name="cloudwatchomni-Type-SloStateTransitionMeasurement-errorBudget"></a>
The error budget allowed and consumed over the window so far.
Type: [SloErrorBudget](API_SloErrorBudget.md) object
Required: No

 ** errorBudgetConsumedRatio **   <a name="cloudwatchomni-Type-SloStateTransitionMeasurement-errorBudgetConsumedRatio"></a>
The share of the error budget consumed. Greater than 1 when the state is CRITICAL.
Type: Double
Required: No

## See Also
<a name="API_SloStateTransitionMeasurement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloStateTransitionMeasurement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloStateTransitionMeasurement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloStateTransitionMeasurement)
