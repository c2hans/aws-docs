---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_IdentityCenterAttributeValues.html
---

# IdentityCenterAttributeValues

The IAM Identity Center user attribute values used for filtering the costs by key and value pairs.

## Contents
<a name="API_budgets_IdentityCenterAttributeValues_Contents"></a>

 ** Key **   <a name="awscostmanagement-Type-budgets_IdentityCenterAttributeValues-Key"></a>
The name of the Identity Center user attribute to filter on. Valid values are `organization`, `division`, `department`, and `costCenter`.
Type: String
Valid Values: `organization | division | department | costCenter`
Required: Yes

 ** MatchOptions **   <a name="awscostmanagement-Type-budgets_IdentityCenterAttributeValues-MatchOptions"></a>
The match options that you can use to filter your results.
Type: Array of strings
Valid Values: `EQUALS | ABSENT | STARTS_WITH | ENDS_WITH | CONTAINS | GREATER_THAN_OR_EQUAL | CASE_SENSITIVE | CASE_INSENSITIVE`
Required: No

 ** Values **   <a name="awscostmanagement-Type-budgets_IdentityCenterAttributeValues-Values"></a>
The specific values of the Identity Center user attribute. You can specify 1 to 200 values. Each value is 1 to 1,024 characters long and can't contain control characters.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 200 items.
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[^\p{Cntrl}\r\n]*`
Required: No

## See Also
<a name="API_budgets_IdentityCenterAttributeValues_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/budgets-2016-10-20/IdentityCenterAttributeValues)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/budgets-2016-10-20/IdentityCenterAttributeValues)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/budgets-2016-10-20/IdentityCenterAttributeValues)
