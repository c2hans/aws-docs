---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_IntentResult.html
---

# IntentResult

An intent generated for a profile.

## Contents
<a name="API_connect-customer-profiles_IntentResult_Contents"></a>

 ** IntentType **   <a name="connect-Type-connect-customer-profiles_IntentResult-IntentType"></a>
The intent type.
Type: String
Valid Values: `PRICE_SENSITIVITY | WEB_SESSION_SUMMARY | UPGRADE_UPSELL_PROPENSITY | LAST_SEARCH_INTENT`
Required: Yes

 ** Summary **   <a name="connect-Type-connect-customer-profiles_IntentResult-Summary"></a>
A natural language summary of the intent. This is returned for the `WEB_SESSION_SUMMARY` and `LAST_SEARCH_INTENT` intent types.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4000.
Required: No

 ** Value **   <a name="connect-Type-connect-customer-profiles_IntentResult-Value"></a>
The classification of the intent, such as `HIGH` or `LOW`. This is returned for the `PRICE_SENSITIVITY` and `UPGRADE_UPSELL_PROPENSITY` intent types.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: No

## See Also
<a name="API_connect-customer-profiles_IntentResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/IntentResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/IntentResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/IntentResult)
