---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_EntitlementReason.html
---

# EntitlementReason

The reason behind an entitlement decision.

## Contents
<a name="API_EntitlementReason_Contents"></a>

 ** category **   <a name="appmonetization-Type-EntitlementReason-category"></a>
The category of the reason for the decision.
Type: String
Valid Values: `CAPABILITY | USAGE | SYSTEM`
Required: Yes

 ** code **   <a name="appmonetization-Type-EntitlementReason-code"></a>
The specific reason code for the decision.
Type: String
Valid Values: `ALLOWED | WITHIN_QUOTA | NO_QUOTA_RESTRICTION | OVERAGE_ACCRUING | SERVICE_DEGRADED | PAYMENT_PAST_DUE | COVERED_BY_PURCHASED_UNITS | NO_SUBSCRIPTION | SUBSCRIPTION_INACTIVE | CAPABILITY_NOT_INCLUDED | QUOTA_EXCEEDED | SUBSCRIPTION_SUSPENDED | OUT_OF_UNITS`
Required: Yes

## See Also
<a name="API_EntitlementReason_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/EntitlementReason)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/EntitlementReason)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/EntitlementReason)
