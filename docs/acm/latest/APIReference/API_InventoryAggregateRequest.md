---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryAggregateRequest.html
---

# InventoryAggregateRequest

Selects one aggregate and its options. Set exactly one member. Only `HighestFindingSeverity` takes options.

## Contents
<a name="API_InventoryAggregateRequest_Contents"></a>

**Note**
In the following list, the required parameters are described first.

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** ExpiryWindow **   <a name="ACM-Type-InventoryAggregateRequest-ExpiryWindow"></a>
Requests expiry-window groups.
Type: [InventoryExpiryWindowOptions](API_InventoryExpiryWindowOptions.md) object
Required: No

 ** HighestFindingSeverity **   <a name="ACM-Type-InventoryAggregateRequest-HighestFindingSeverity"></a>
Requests groups by the highest severity among each certificate's open findings.
Type: [InventoryHighestFindingSeverityOptions](API_InventoryHighestFindingSeverityOptions.md) object
Required: No

 ** InUse **   <a name="ACM-Type-InventoryAggregateRequest-InUse"></a>
Requests usage-presence groups.
Type: [InventoryInUseOptions](API_InventoryInUseOptions.md) object
Required: No

 ** IssuanceType **   <a name="ACM-Type-InventoryAggregateRequest-IssuanceType"></a>
Requests issuance-type groups.
Type: [InventoryIssuanceTypeOptions](API_InventoryIssuanceTypeOptions.md) object
Required: No

 ** KeyAlgorithm **   <a name="ACM-Type-InventoryAggregateRequest-KeyAlgorithm"></a>
Requests key-algorithm groups.
Type: [InventoryKeyAlgorithmOptions](API_InventoryKeyAlgorithmOptions.md) object
Required: No

 ** Region **   <a name="ACM-Type-InventoryAggregateRequest-Region"></a>
Requests Region groups.
Type: [InventoryRegionOptions](API_InventoryRegionOptions.md) object
Required: No

## See Also
<a name="API_InventoryAggregateRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryAggregateRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryAggregateRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryAggregateRequest)
