---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_IntentError.html
---

# IntentError

An error for an intent type that couldn't be generated.

## Contents
<a name="API_connect-customer-profiles_IntentError_Contents"></a>

 ** Code **   <a name="connect-Type-connect-customer-profiles_IntentError-Code"></a>
The error code that describes why the intent couldn't be generated.
Type: String
Valid Values: `INSUFFICIENT_DATA | INTENT_NOT_ENABLED | INTERNAL_SERVER_ERROR`
Required: Yes

 ** IntentType **   <a name="connect-Type-connect-customer-profiles_IntentError-IntentType"></a>
The intent type that couldn't be generated.
Type: String
Valid Values: `PRICE_SENSITIVITY | WEB_SESSION_SUMMARY | UPGRADE_UPSELL_PROPENSITY | LAST_SEARCH_INTENT`
Required: Yes

 ** Message **   <a name="connect-Type-connect-customer-profiles_IntentError-Message"></a>
A message that describes the error.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

## See Also
<a name="API_connect-customer-profiles_IntentError_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/IntentError)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/IntentError)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/IntentError)
