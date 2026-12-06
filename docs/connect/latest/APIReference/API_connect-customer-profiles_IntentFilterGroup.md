---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_IntentFilterGroup.html
---

# IntentFilterGroup

A group of intent conditions that are combined using a logical operator.

## Contents
<a name="API_connect-customer-profiles_IntentFilterGroup_Contents"></a>

 ** Conditions **   <a name="connect-Type-connect-customer-profiles_IntentFilterGroup-Conditions"></a>
A list of intent conditions. You can specify up to 5 conditions, and each intent type can appear at most once in a group.
Type: Array of [IntentFilterCondition](API_connect-customer-profiles_IntentFilterCondition.md) objects
Array Members: Minimum number of 1 item. Maximum number of 5 items.
Required: Yes

 ** LogicalOperator **   <a name="connect-Type-connect-customer-profiles_IntentFilterGroup-LogicalOperator"></a>
The operator used to combine the conditions in the group.
Type: String
Valid Values: `ANY | ALL | NONE`
Required: Yes

## See Also
<a name="API_connect-customer-profiles_IntentFilterGroup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/IntentFilterGroup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/IntentFilterGroup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/IntentFilterGroup)
