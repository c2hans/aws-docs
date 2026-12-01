---
source_url: https://docs.aws.amazon.com/appmonetization/latest/APIReference/API_AppQuotaConfig.html
---

# AppQuotaConfig

How one metric is priced on a plan: exactly one of a flat grant or a tiered-priced grant. Both arms carry the free allowance (`includedQuantity`) with the same meaning.

## Contents
<a name="API_AppQuotaConfig_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** flat **   <a name="appmonetization-Type-AppQuotaConfig-flat"></a>
A flat grant: free allowance plus an optional overage policy.
Type: [AppQuota](API_AppQuota.md) object
Required: No

 ** tiered **   <a name="appmonetization-Type-AppQuotaConfig-tiered"></a>
A tiered-priced grant: free allowance plus a tier-ladder price schedule.
Type: [AppTieredQuota](API_AppTieredQuota.md) object
Required: No

## See Also
<a name="API_AppQuotaConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/appmonetization-2022-07-26/AppQuotaConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/appmonetization-2022-07-26/AppQuotaConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/appmonetization-2022-07-26/AppQuotaConfig)
