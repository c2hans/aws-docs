---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_IntentFilterDefinition.html
---

# IntentFilterDefinition

Defines a filter on the intents of a profile. An event trigger with an intent filter triggers the destination only for profiles whose intents meet the filter.

## Contents
<a name="API_connect-customer-profiles_IntentFilterDefinition_Contents"></a>

 ** Groups **   <a name="connect-Type-connect-customer-profiles_IntentFilterDefinition-Groups"></a>
A list of groups of intent conditions. Only one group is supported.
Type: Array of [IntentFilterGroup](API_connect-customer-profiles_IntentFilterGroup.md) objects
Array Members: Fixed number of 1 item.
Required: Yes

 ** LogicalOperator **   <a name="connect-Type-connect-customer-profiles_IntentFilterDefinition-LogicalOperator"></a>
The operator used to combine the groups.
Type: String
Valid Values: `ANY | ALL | NONE`
Required: Yes

## See Also
<a name="API_connect-customer-profiles_IntentFilterDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/IntentFilterDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/IntentFilterDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/IntentFilterDefinition)
