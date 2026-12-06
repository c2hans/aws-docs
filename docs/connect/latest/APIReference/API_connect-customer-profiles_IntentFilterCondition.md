---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_IntentFilterCondition.html
---

# IntentFilterCondition

A condition that an intent of a profile must meet.

## Contents
<a name="API_connect-customer-profiles_IntentFilterCondition_Contents"></a>

 ** ComparisonOperator **   <a name="connect-Type-connect-customer-profiles_IntentFilterCondition-ComparisonOperator"></a>
The operator used to compare the intent against the values. For `PRICE_SENSITIVITY` and `UPGRADE_UPSELL_PROPENSITY`, use `INCLUSIVE`, `EXCLUSIVE`, `EQUAL`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL`, `LESS_THAN`, or `LESS_THAN_OR_EQUAL`. For `LAST_SEARCH_INTENT`, use `CONTAINS`.
Type: String
Valid Values: `INCLUSIVE | EXCLUSIVE | CONTAINS | GREATER_THAN | LESS_THAN | GREATER_THAN_OR_EQUAL | LESS_THAN_OR_EQUAL | EQUAL`
Required: Yes

 ** Intent **   <a name="connect-Type-connect-customer-profiles_IntentFilterCondition-Intent"></a>
The intent to evaluate.
Type: [Intent](API_connect-customer-profiles_Intent.md) object
Required: Yes

 ** Values **   <a name="connect-Type-connect-customer-profiles_IntentFilterCondition-Values"></a>
A list of values used for comparison. For `PRICE_SENSITIVITY` and `UPGRADE_UPSELL_PROPENSITY`, specify exactly one value, `HIGH` or `LOW`. For `LAST_SEARCH_INTENT`, specify up to 10 search phrases. The condition is met if the last search intent of the profile contains any of the phrases.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

## See Also
<a name="API_connect-customer-profiles_IntentFilterCondition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/IntentFilterCondition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/IntentFilterCondition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/IntentFilterCondition)
