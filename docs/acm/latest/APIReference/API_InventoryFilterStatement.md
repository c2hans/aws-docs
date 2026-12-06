---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryFilterStatement.html
---

# InventoryFilterStatement

A filter: one predicate, or `And`, `Or`, or `Not` over other statements. Set exactly one member. An `And` or `Or` list holds 1 to 15 statements. Statements nest at most 3 levels deep, and a filter holds at most 20 predicates.

## Contents
<a name="API_InventoryFilterStatement_Contents"></a>

**Note**
In the following list, the required parameters are described first.

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** And **   <a name="ACM-Type-InventoryFilterStatement-And"></a>
Matches certificates that match every statement.
Type: Array of [InventoryFilterStatement](API_InventoryFilterStatement.md) objects
Array Members: Minimum number of 1 item. Maximum number of 15 items.
Required: No

 ** Filter **   <a name="ACM-Type-InventoryFilterStatement-Filter"></a>
Matches certificates that match the predicate.
Type: [InventoryFilterPredicate](API_InventoryFilterPredicate.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** Not **   <a name="ACM-Type-InventoryFilterStatement-Not"></a>
Matches certificates that do not match the statement.
Type: [InventoryFilterStatement](API_InventoryFilterStatement.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** Or **   <a name="ACM-Type-InventoryFilterStatement-Or"></a>
Matches certificates that match at least one statement.
Type: Array of [InventoryFilterStatement](API_InventoryFilterStatement.md) objects
Array Members: Minimum number of 1 item. Maximum number of 15 items.
Required: No

## See Also
<a name="API_InventoryFilterStatement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryFilterStatement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryFilterStatement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryFilterStatement)
