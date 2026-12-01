---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloAlertCondition.html
---

# SloAlertCondition

The condition of an SLO alert. Exactly one member is set.

## Contents
<a name="API_SloAlertCondition_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** burnRate **   <a name="cloudwatchomni-Type-SloAlertCondition-burnRate"></a>
Fire on how fast the error budget is being spent.
Type: [SloBurnRateCondition](API_SloBurnRateCondition.md) object
Required: No

 ** errorBudget **   <a name="cloudwatchomni-Type-SloAlertCondition-errorBudget"></a>
Fire on how much of the error budget has been spent.
Type: [SloErrorBudgetCondition](API_SloErrorBudgetCondition.md) object
Required: No

## See Also
<a name="API_SloAlertCondition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloAlertCondition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloAlertCondition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloAlertCondition)
