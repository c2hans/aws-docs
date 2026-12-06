---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryTierScheduledChange.html
---

# InventoryTierScheduledChange

A scheduled change to the ACM plan: a move to a lower plan, or the end of the plan. A move to a higher plan takes effect immediately, so it is never scheduled.

## Contents
<a name="API_InventoryTierScheduledChange_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** EffectiveAt **   <a name="ACM-Type-InventoryTierScheduledChange-EffectiveAt"></a>
When the change takes effect.
Type: Timestamp
Required: Yes

 ** Tier **   <a name="ACM-Type-InventoryTierScheduledChange-Tier"></a>
The lower plan that takes effect. Absent when the plan ends with no plan to follow.
Type: String
Valid Values: `ESSENTIALS | PRO`
Required: No

## See Also
<a name="API_InventoryTierScheduledChange_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryTierScheduledChange)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryTierScheduledChange)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryTierScheduledChange)
