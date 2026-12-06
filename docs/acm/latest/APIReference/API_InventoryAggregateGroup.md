---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryAggregateGroup.html
---

# InventoryAggregateGroup

A group in an aggregate result. For `EXPIRY_WINDOW`, `MinDays` and `MaxDays` bound the window. For the other aggregates, `Value` is the group key.

## Contents
<a name="API_InventoryAggregateGroup_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Count **   <a name="ACM-Type-InventoryAggregateGroup-Count"></a>
The number of certificates in the group.
Type: Long
Required: Yes

 ** MaxDays **   <a name="ACM-Type-InventoryAggregateGroup-MaxDays"></a>
The inclusive upper bound, in whole days remaining. It is -1 on the expired `EXPIRY_WINDOW` group, and absent on the 91 or more group.
Type: Integer
Required: No

 ** MinDays **   <a name="ACM-Type-InventoryAggregateGroup-MinDays"></a>
Inclusive lower bound, in whole days remaining. Absent on the expired `EXPIRY_WINDOW` group, which has `MaxDays` -1.
Type: Integer
Required: No

 ** Value **   <a name="ACM-Type-InventoryAggregateGroup-Value"></a>
The group key for a ranked aggregate: the `IssuanceType` value, the Region code, "`true`" or "`false`" for `IN_USE`, the `InventoryKeyAlgorithm` value, or the `CertificateHealthSeverity` value. Absent for `EXPIRY_WINDOW`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

## See Also
<a name="API_InventoryAggregateGroup_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryAggregateGroup)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryAggregateGroup)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryAggregateGroup)
