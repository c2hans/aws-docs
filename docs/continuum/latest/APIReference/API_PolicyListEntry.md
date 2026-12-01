---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_PolicyListEntry.html
---

# PolicyListEntry

One customer-owned or service-managed policy returned by the list operation.

## Contents
<a name="API_PolicyListEntry_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** managedPolicy **   <a name="continuum-Type-PolicyListEntry-managedPolicy"></a>
A service-managed policy.
Type: [ManagedPolicySummary](API_ManagedPolicySummary.md) object
Required: No

 ** policy **   <a name="continuum-Type-PolicyListEntry-policy"></a>
A customer-managed policy.
Type: [PolicySummary](API_PolicySummary.md) object
Required: No

## See Also
<a name="API_PolicyListEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/PolicyListEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/PolicyListEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/PolicyListEntry)
