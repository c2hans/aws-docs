---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloErrorBudgetCondition.html
---

# SloErrorBudgetCondition

An error-budget condition on the share of the error budget consumed over the SLO's window, from 0 to 1. At least one threshold is required; each is breached at or above its value. A criticalThreshold of 1 fires when the SLO itself misses its target.

## Contents
<a name="API_SloErrorBudgetCondition_Contents"></a>

 ** criticalThreshold **   <a name="cloudwatchomni-Type-SloErrorBudgetCondition-criticalThreshold"></a>
The alert is CRITICAL when the consumed ratio reaches or exceeds this value. Greater than 0 and at most 1, and greater than warningThreshold when both are set.
Type: Double
Required: No

 ** warningThreshold **   <a name="cloudwatchomni-Type-SloErrorBudgetCondition-warningThreshold"></a>
The alert is WARNING when the consumed ratio reaches or exceeds this value. Greater than 0 and at most 1.
Type: Double
Required: No

## See Also
<a name="API_SloErrorBudgetCondition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloErrorBudgetCondition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloErrorBudgetCondition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloErrorBudgetCondition)
