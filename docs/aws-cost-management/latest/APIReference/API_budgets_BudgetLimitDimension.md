---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_BudgetLimitDimension.html
---

# BudgetLimitDimension

A dimension that a budget limit applies to separately for each value.

## Contents
<a name="API_budgets_BudgetLimitDimension_Contents"></a>

 ** Key **   <a name="awscostmanagement-Type-budgets_BudgetLimitDimension-Key"></a>
The key of the dimension. The key must be the same value as the budget's `SpendAttributions`. Valid values are the following:
+  `IDENTITY_CENTER_USER` – Applies separately to each IAM Identity Center user.
+  `IAM_PRINCIPAL` – Applies separately to each IAM user or role.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** Type **   <a name="awscostmanagement-Type-budgets_BudgetLimitDimension-Type"></a>
The type of the dimension. The only valid value is `DIMENSION`.
Type: String
Valid Values: `DIMENSION`
Required: Yes

## See Also
<a name="API_budgets_BudgetLimitDimension_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/budgets-2016-10-20/BudgetLimitDimension)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/budgets-2016-10-20/BudgetLimitDimension)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/budgets-2016-10-20/BudgetLimitDimension)
