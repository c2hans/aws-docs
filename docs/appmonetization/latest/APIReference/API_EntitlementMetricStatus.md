---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_EntitlementMetricStatus.html
---

# EntitlementMetricStatus

The quota status of a single metric for the period.

## Contents
<a name="API_EntitlementMetricStatus_Contents"></a>

 ** includedQuantity **   <a name="appmonetization-Type-EntitlementMetricStatus-includedQuantity"></a>
The quantity included for the period, prorated after a mid-period plan change. Only metrics with a limit are listed.
Type: Long
Required: Yes

 ** metricId **   <a name="appmonetization-Type-EntitlementMetricStatus-metricId"></a>
The ID of the metric.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Za-z0-9_-]+`
Required: Yes

 ** remainingQuantity **   <a name="appmonetization-Type-EntitlementMetricStatus-remainingQuantity"></a>
max(0, includedQuantity - usedQuantity).
Type: Long
Required: Yes

 ** usedQuantity **   <a name="appmonetization-Type-EntitlementMetricStatus-usedQuantity"></a>
The quantity of the metric already used in the current period.
Type: Long
Required: Yes

## See Also
<a name="API_EntitlementMetricStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/EntitlementMetricStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/EntitlementMetricStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/EntitlementMetricStatus)
