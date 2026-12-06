---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_Intent.html
---

# Intent

Identifies an intent by its intent domain and intent type.

## Contents
<a name="API_connect-customer-profiles_Intent_Contents"></a>

 ** IntentDomain **   <a name="connect-Type-connect-customer-profiles_Intent-IntentDomain"></a>
The intent domain of the intent. The only supported value is `DEFAULT`.
Type: String
Valid Values: `DEFAULT`
Required: Yes

 ** Type **   <a name="connect-Type-connect-customer-profiles_Intent-Type"></a>
The intent type. You can use `PRICE_SENSITIVITY`, `UPGRADE_UPSELL_PROPENSITY`, or `LAST_SEARCH_INTENT`. `WEB_SESSION_SUMMARY` can't be used in an intent filter.
Type: String
Valid Values: `PRICE_SENSITIVITY | WEB_SESSION_SUMMARY | UPGRADE_UPSELL_PROPENSITY | LAST_SEARCH_INTENT`
Required: Yes

## See Also
<a name="API_connect-customer-profiles_Intent_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/Intent)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/Intent)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/Intent)
