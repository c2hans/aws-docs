---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_DelegationStatusFilter.html
---

# DelegationStatusFilter

A list filter condition on the status of a delegation.

## Contents
<a name="API_DelegationStatusFilter_Contents"></a>

 ** Comparison **   <a name="CODA-Type-DelegationStatusFilter-Comparison"></a>
The comparison applied to `Value`.
Type: String
Valid Values: `EQUALS | CONTAINS`
Required: Yes

 ** Value **   <a name="CODA-Type-DelegationStatusFilter-Value"></a>
The status to compare with. If the condition has no value, the request fails.
Type: String
Valid Values: `REQUESTED | REJECTED | CANCELLED | ACCEPTED | REQUEST_EXPIRED | EXPIRED | REVOKED | SUSPENDED`
Required: No

## See Also
<a name="API_DelegationStatusFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/DelegationStatusFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/DelegationStatusFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/DelegationStatusFilter)
