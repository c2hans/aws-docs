---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryTierConfiguration.html
---

# InventoryTierConfiguration

The organization's ACM plan, whether it is in effect yet, and any scheduled change to it.

## Contents
<a name="API_InventoryTierConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Status **   <a name="ACM-Type-InventoryTierConfiguration-Status"></a>
 `PENDING` while a requested plan is not yet in effect. `ACTIVE` after it takes effect.
Type: String
Valid Values: `PENDING | ACTIVE`
Required: Yes

 ** Tier **   <a name="ACM-Type-InventoryTierConfiguration-Tier"></a>
The plan in effect, or, while `Status` is `PENDING`, the plan being applied.
Type: String
Valid Values: `ESSENTIALS | PRO`
Required: Yes

 ** ScheduledChange **   <a name="ACM-Type-InventoryTierConfiguration-ScheduledChange"></a>
A scheduled change that is not yet in effect: a move to a lower plan, or the end of the plan. Absent when no change is scheduled.
Type: [InventoryTierScheduledChange](API_InventoryTierScheduledChange.md) object
Required: No

## See Also
<a name="API_InventoryTierConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryTierConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryTierConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryTierConfiguration)
