---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryAggregateResult.html
---

# InventoryAggregateResult

One requested aggregate and its groups. `EXPIRY_WINDOW` returns its six fixed groups, including empty ones. The other aggregates omit empty groups, order groups by `Count`, descending, and return at most 100 groups. `OtherCount` carries the remainder.

## Contents
<a name="API_InventoryAggregateResult_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Aggregate **   <a name="ACM-Type-InventoryAggregateResult-Aggregate"></a>
The aggregate whose groups this result holds, such as `EXPIRY_WINDOW`.
Type: String
Valid Values: `EXPIRY_WINDOW | ISSUANCE_TYPE | REGION | IN_USE | KEY_ALGORITHM | HIGHEST_FINDING_SEVERITY`
Required: Yes

 ** Status **   <a name="ACM-Type-InventoryAggregateResult-Status"></a>
The result has one of these states:
+  `COMPLETE`: the result includes `Groups`.
+  `FAILED`: the result omits `Groups`.
Type: String
Valid Values: `COMPLETE | FAILED`
Required: Yes

 ** CertificateTypeGroups **   <a name="ACM-Type-InventoryAggregateResult-CertificateTypeGroups"></a>
The severity groups of each certificate type. Present only on a `COMPLETE` `HIGHEST_FINDING_SEVERITY` result requested with `GroupBy` `CERTIFICATE_TYPE`.
Type: Array of [InventoryCertificateTypeGroup](API_InventoryCertificateTypeGroup.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** Groups **   <a name="ACM-Type-InventoryAggregateResult-Groups"></a>
Present only when `Status` is `COMPLETE`. Can be empty for a ranked aggregate.
Type: Array of [InventoryAggregateGroup](API_InventoryAggregateGroup.md) objects
Array Members: Minimum number of 0 items. Maximum number of 100 items.
Required: No

 ** OtherCount **   <a name="ACM-Type-InventoryAggregateResult-OtherCount"></a>
The total count of certificates in ranked groups beyond the 100 returned. Absent when every group was returned.
Type: Long
Required: No

 ** UpdatedAt **   <a name="ACM-Type-InventoryAggregateResult-UpdatedAt"></a>
When this aggregate's counts were last computed. Absent when `Status` is `FAILED` or the counts have not been computed yet.
Type: Timestamp
Required: No

## See Also
<a name="API_InventoryAggregateResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryAggregateResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryAggregateResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryAggregateResult)
