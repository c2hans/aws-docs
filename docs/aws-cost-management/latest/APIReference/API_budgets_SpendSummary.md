---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_SpendSummary.html
---

# SpendSummary

A read-only summary of a budget's spend for the current budget period.

## Contents
<a name="API_budgets_SpendSummary_Contents"></a>

 ** LastUpdatedTime **   <a name="awscostmanagement-Type-budgets_SpendSummary-LastUpdatedTime"></a>
The time when AWS Budgets last updated the spend for the current period.
Type: Timestamp
Required: No

 ** LimitsReached **   <a name="awscostmanagement-Type-budgets_SpendSummary-LimitsReached"></a>
The number of budget limits that have been reached in the current period. AWS Budgets doesn't return this field for a budget that has no `BudgetLimitDimensions`.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** PrincipalsWithSpend **   <a name="awscostmanagement-Type-budgets_SpendSummary-PrincipalsWithSpend"></a>
The number of principals that have spend in the current period. AWS Budgets doesn't return this field for a budget without `BudgetLimitDimensions`.
Type: Integer
Valid Range: Minimum value of 0.
Required: No

 ** TotalSpend **   <a name="awscostmanagement-Type-budgets_SpendSummary-TotalSpend"></a>
The total spend of the budget in the current period.
Type: [Spend](API_budgets_Spend.md) object
Required: No

## See Also
<a name="API_budgets_SpendSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/budgets-2016-10-20/SpendSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/budgets-2016-10-20/SpendSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/budgets-2016-10-20/SpendSummary)
