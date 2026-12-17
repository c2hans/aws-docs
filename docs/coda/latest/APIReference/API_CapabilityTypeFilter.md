---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_CapabilityTypeFilter.html
---

# CapabilityTypeFilter

A list filter condition on the type of a capability.

## Contents
<a name="API_CapabilityTypeFilter_Contents"></a>

 ** Comparison **   <a name="CODA-Type-CapabilityTypeFilter-Comparison"></a>
The comparison applied to `Value`.
Type: String
Valid Values: `EQUALS | CONTAINS`
Required: Yes

 ** Value **   <a name="CODA-Type-CapabilityTypeFilter-Value"></a>
The type to compare with. If the condition has no value, the request fails.
Type: String
Valid Values: `DELEGATION_AND_ACCESS | DELEGATION_ONLY`
Required: No

## See Also
<a name="API_CapabilityTypeFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/CapabilityTypeFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/CapabilityTypeFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/CapabilityTypeFilter)
