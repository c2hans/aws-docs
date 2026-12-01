---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_AppTieredQuota.html
---

# AppTieredQuota

A metric grant priced by a tiered schedule (the `tiered` arm of `AppQuotaConfig`). The free allowance (`includedQuantity`) is set separately from the price schedule and may be 0 (tier-priced from the first charged unit). Carries no overage members: a tiered grant is priced by its tiers, never by an overage policy. See TieredPrice.

## Contents
<a name="API_AppTieredQuota_Contents"></a>

 ** includedQuantity **   <a name="appmonetization-Type-AppTieredQuota-includedQuantity"></a>
The free allowance included with the plan for this metric. May be 0, in which case the metric is tier-priced from the first charged unit.
Type: Long
Valid Range: Minimum value of 0.
Required: Yes

 ** tieredPrice **   <a name="appmonetization-Type-AppTieredQuota-tieredPrice"></a>
The tiered price schedule applied to charged usage for this metric.
Type: [TieredPrice](API_TieredPrice.md) object
Required: Yes

 ** maxQuantity **   <a name="appmonetization-Type-AppTieredQuota-maxQuantity"></a>
Usage at which further entitlement checks for this metric are denied, in whole units per billing period, counting the included allowance. Must be at least includedQuantity (equal is a hard stop at the allowance) and is allowed only on a grant that charges past its allowance. Checked at entitlement time against usage already recorded; one allowed action's quantity is not clamped. Prepaid usage-pack units sit outside it. One cap per billing period. Absent means no cap.
Type: Long
Valid Range: Minimum value of 0.
Required: No

## See Also
<a name="API_AppTieredQuota_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/AppTieredQuota)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/AppTieredQuota)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/AppTieredQuota)
