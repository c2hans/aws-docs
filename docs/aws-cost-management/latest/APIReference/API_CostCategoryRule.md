---
source_url: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategoryRule.html
---

# CostCategoryRule

Rules are processed in order. If there are multiple rules that match the line item, then the first rule to match is used to determine that cost category value.

## Contents
<a name="API_CostCategoryRule_Contents"></a>

 ** InheritedValue **   <a name="awscostmanagement-Type-CostCategoryRule-InheritedValue"></a>
The value the line item is categorized as if the line item contains the matched dimension.
Type: [CostCategoryInheritedValueDimension](API_CostCategoryInheritedValueDimension.md) object
Required: No

 ** Rule **   <a name="awscostmanagement-Type-CostCategoryRule-Rule"></a>
An [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object used to categorize costs. This supports dimensions, tags, cost categories, product attributes, and nested expressions. You must specify `Rule` for `REGULAR` rules. Don't specify it for `INHERITED_VALUE` rules.
The supported dimensions are `LINKED_ACCOUNT`, `LINKED_ACCOUNT_NAME`, `SERVICE`, `SERVICE_CODE`, `RECORD_TYPE`, `REGION`, `USAGE_TYPE`, and `BILLING_ENTITY`.
 `SERVICE` is the service name that AWS Cost Explorer shows, such as `EC2 - Other`. `SERVICE_CODE` is the product code as shown in the AWS Cost and Usage Report, such as `AmazonEC2`. They are separate dimensions.
Tags, cost categories, product attributes, and the `LINKED_ACCOUNT_NAME`, `SERVICE`, and `USAGE_TYPE` dimensions support the `CONTAINS`, `STARTS_WITH`, and `ENDS_WITH` match options. Only tags support the `ABSENT` match option.
For the product attribute keys and how product attribute conditions match, see [Product attributes](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html#cost-categories-product-attributes) in the * AWS Billing and Cost Management User Guide*.
For more information about supported dimensions and operations, see [Supported dimensions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html#cost-categories-dimensions) and [Supported operations](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html#cost-categories-ops) in the * AWS Billing and Cost Management User Guide*.
 `RECORD_TYPE` is a dimension used for Cost Explorer APIs, and is also supported for cost category expressions. This dimension uses different terms, depending on whether you're using the console or API/JSON editor. For a detailed comparison, see [Term Comparisons](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html#cost-categories-terms) in the * AWS Billing and Cost Management User Guide*.
Type: [Expression](API_Expression.md) object
Required: No

 ** Type **   <a name="awscostmanagement-Type-CostCategoryRule-Type"></a>
You can define the `CostCategoryRule` rule type as either `REGULAR` or `INHERITED_VALUE`. The `INHERITED_VALUE` rule type adds the flexibility to define a rule that dynamically inherits the cost category value. This value is from the dimension value that's defined by `CostCategoryInheritedValueDimension`. For example, suppose that you want to costs to be dynamically grouped based on the value of a specific tag key. First, choose an inherited value rule type, and then choose the tag dimension and specify the tag key to use.
Type: String
Valid Values: `REGULAR | INHERITED_VALUE`
Required: No

 ** Value **   <a name="awscostmanagement-Type-CostCategoryRule-Value"></a>
The cost category value that AWS assigns to a cost when the cost matches the `Rule` expression. You must specify `Value` for `REGULAR` rules. Don't specify it for `INHERITED_VALUE` rules. These rules take their value from `InheritedValue`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$`
Required: No

## See Also
<a name="API_CostCategoryRule_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ce-2017-10-25/CostCategoryRule)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ce-2017-10-25/CostCategoryRule)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ce-2017-10-25/CostCategoryRule)
