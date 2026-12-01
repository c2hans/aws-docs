---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_AppQuota.html
---

# AppQuota

A flat metric grant on a plan: a free allowance plus an optional overage policy for usage beyond it. The flat arm of AppQuotaConfig.

## Contents
<a name="API_AppQuota_Contents"></a>

 ** includedQuantity **   <a name="appmonetization-Type-AppQuota-includedQuantity"></a>
The free allowance included with the plan for this metric.
Type: Long
Valid Range: Minimum value of 0.
Required: Yes

 ** maxQuantity **   <a name="appmonetization-Type-AppQuota-maxQuantity"></a>
Usage at which further entitlement checks for this metric are denied, in whole units per billing period, counting the included allowance. Must be at least includedQuantity (equal is a hard stop at the allowance) and is allowed only on a grant that charges past its allowance. Checked at entitlement time against usage already recorded; one allowed action's quantity is not clamped. Prepaid usage-pack units sit outside it. One cap per billing period. Absent means no cap.
Type: Long
Valid Range: Minimum value of 0.
Required: No

 ** overagePolicy **   <a name="appmonetization-Type-AppQuota-overagePolicy"></a>
How usage beyond the included allowance is handled.
Type: String
Valid Values: `NO_OVERAGE_THROTTLE | APPLY_FIXED_OVERAGE | APPLY_TIERED_OVERAGE`
Required: No

 ** overagePrice **   <a name="appmonetization-Type-AppQuota-overagePrice"></a>
The per-unit price charged for usage beyond the included allowance under a fixed overage policy.
Type: [Price](API_Price.md) object
Required: No

 ** tieredOverage **   <a name="appmonetization-Type-AppQuota-tieredOverage"></a>
The tiered overage schedule applied to usage beyond the included allowance under a tiered overage policy.
Type: [TieredOverage](API_TieredOverage.md) object
Required: No

## See Also
<a name="API_AppQuota_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/AppQuota)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/AppQuota)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/AppQuota)
