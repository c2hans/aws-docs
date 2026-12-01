---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_PerBudgetSpendItem.html
---

# PerBudgetSpendItem

A principal's spend in one budget for that budget's current period.

## Contents
<a name="API_budgets_PerBudgetSpendItem_Contents"></a>

 ** BudgetLimit **   <a name="awscostmanagement-Type-budgets_PerBudgetSpendItem-BudgetLimit"></a>
The budget limit that applies to the principal.
Type: [Spend](API_budgets_Spend.md) object
Required: No

 ** BudgetLimitDimensions **   <a name="awscostmanagement-Type-budgets_PerBudgetSpendItem-BudgetLimitDimensions"></a>
The dimension that the budget limit applies to.
Type: Array of [BudgetLimitDimension](API_budgets_BudgetLimitDimension.md) objects
Array Members: Minimum number of 0 items. Maximum number of 1 item.
Required: No

 ** BudgetName **   <a name="awscostmanagement-Type-budgets_PerBudgetSpendItem-BudgetName"></a>
The name of the budget.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 100.
Pattern: `^(?![^:\\]*/action/|(?i).*<script>.*</script>.*)[^:\\]+$`
Required: No

 ** Keys **   <a name="awscostmanagement-Type-budgets_PerBudgetSpendItem-Keys"></a>
The values of the budget's `BudgetLimitDimensions`, in the same order. For a budget with a limit for each principal, this is the ID of the principal. For a budget with one limit for all principals, the list is empty.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 2 items.
Length Constraints: Minimum length of 0. Maximum length of 2048.
Required: No

 ** LastUpdatedTime **   <a name="awscostmanagement-Type-budgets_PerBudgetSpendItem-LastUpdatedTime"></a>
The time when AWS Budgets last updated the spend for the current period.
Type: Timestamp
Required: No

 ** LastUsageTime **   <a name="awscostmanagement-Type-budgets_PerBudgetSpendItem-LastUsageTime"></a>
The time of the principal's most recent usage that counts toward the budget.
Type: Timestamp
Required: No

 ** LimitStatus **   <a name="awscostmanagement-Type-budgets_PerBudgetSpendItem-LimitStatus"></a>
Specifies whether the principal's spend has reached the budget limit.
Type: String
Valid Values: `WITHIN_LIMIT | LIMIT_REACHED`
Required: No

 ** Spend **   <a name="awscostmanagement-Type-budgets_PerBudgetSpendItem-Spend"></a>
The principal's spend in the budget for the current period.
Type: [Spend](API_budgets_Spend.md) object
Required: No

 ** TimePeriod **   <a name="awscostmanagement-Type-budgets_PerBudgetSpendItem-TimePeriod"></a>
The current period of the budget.
Type: [TimePeriod](API_budgets_TimePeriod.md) object
Required: No

## See Also
<a name="API_budgets_PerBudgetSpendItem_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/budgets-2016-10-20/PerBudgetSpendItem)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/budgets-2016-10-20/PerBudgetSpendItem)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/budgets-2016-10-20/PerBudgetSpendItem)
