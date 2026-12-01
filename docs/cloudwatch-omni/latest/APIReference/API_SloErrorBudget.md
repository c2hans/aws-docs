---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloErrorBudget.html
---

# SloErrorBudget

The error budget of an SLO over its window so far.

## Contents
<a name="API_SloErrorBudget_Contents"></a>

 ** unit **   <a name="cloudwatchomni-Type-SloErrorBudget-unit"></a>
Whether the budget is counted in events or in periods.
Type: String
Valid Values: `EVENTS | PERIODS`
Required: Yes

 ** consumed **   <a name="cloudwatchomni-Type-SloErrorBudget-consumed"></a>
The budget spent in the window so far.
Type: Double
Required: No

 ** total **   <a name="cloudwatchomni-Type-SloErrorBudget-total"></a>
The budget allowed in the window so far.
Type: Double
Required: No

## See Also
<a name="API_SloErrorBudget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloErrorBudget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloErrorBudget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloErrorBudget)
