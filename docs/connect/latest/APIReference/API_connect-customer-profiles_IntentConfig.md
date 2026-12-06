---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_IntentConfig.html
---

# IntentConfig

The configuration of a single intent type. Specify exactly one member.

## Contents
<a name="API_connect-customer-profiles_IntentConfig_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** LastSearchIntentConfig **   <a name="connect-Type-connect-customer-profiles_IntentConfig-LastSearchIntentConfig"></a>
The configuration of the `LAST_SEARCH_INTENT` intent type.
Type: [LastSearchIntentConfig](API_connect-customer-profiles_LastSearchIntentConfig.md) object
Required: No

 ** PriceSensitivityConfig **   <a name="connect-Type-connect-customer-profiles_IntentConfig-PriceSensitivityConfig"></a>
The configuration of the `PRICE_SENSITIVITY` intent type.
Type: [PriceSensitivityConfig](API_connect-customer-profiles_PriceSensitivityConfig.md) object
Required: No

 ** UpgradeUpsellPropensityConfig **   <a name="connect-Type-connect-customer-profiles_IntentConfig-UpgradeUpsellPropensityConfig"></a>
The configuration of the `UPGRADE_UPSELL_PROPENSITY` intent type.
Type: [UpgradeUpsellPropensityConfig](API_connect-customer-profiles_UpgradeUpsellPropensityConfig.md) object
Required: No

 ** WebSessionSummaryConfig **   <a name="connect-Type-connect-customer-profiles_IntentConfig-WebSessionSummaryConfig"></a>
The configuration of the `WEB_SESSION_SUMMARY` intent type.
Type: [WebSessionSummaryConfig](API_connect-customer-profiles_WebSessionSummaryConfig.md) object
Required: No

## See Also
<a name="API_connect-customer-profiles_IntentConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/IntentConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/IntentConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/IntentConfig)
