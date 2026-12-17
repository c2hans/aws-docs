---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategorySplitChargeRuleParameter.html
---

# CostCategorySplitChargeRuleParameter

The parameters for a split charge method.

## Contents
<a name="API_CostCategorySplitChargeRuleParameter_Contents"></a>

 ** Type **   <a name="awscostmanagement-Type-CostCategorySplitChargeRuleParameter-Type"></a>
The parameter type.
Type: String
Valid Values: `ALLOCATION_PERCENTAGES`
Required: Yes

 ** Values **   <a name="awscostmanagement-Type-CostCategorySplitChargeRuleParameter-Values"></a>
The parameter values. For `ALLOCATION_PERCENTAGES`, specify one percentage for each target, in the same order as `Targets`. The percentages must add up to 100.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 500 items.
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[\S\s]*`
Required: Yes

## See Also
<a name="API_CostCategorySplitChargeRuleParameter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ce-2017-10-25/CostCategorySplitChargeRuleParameter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ce-2017-10-25/CostCategorySplitChargeRuleParameter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ce-2017-10-25/CostCategorySplitChargeRuleParameter)
