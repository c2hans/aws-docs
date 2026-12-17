---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_RenewalStatusFilter.html
---

# RenewalStatusFilter

A list filter condition on the renewal status of a delegation.

## Contents
<a name="API_RenewalStatusFilter_Contents"></a>

 ** Comparison **   <a name="CODA-Type-RenewalStatusFilter-Comparison"></a>
The comparison applied to `Value`.
Type: String
Valid Values: `EQUALS | CONTAINS`
Required: Yes

 ** Value **   <a name="CODA-Type-RenewalStatusFilter-Value"></a>
The renewal status to compare with. If the condition has no value, the request fails.
Type: String
Valid Values: `PENDING_RENEWAL | RENEWED | RENEWAL_REJECTED | RENEWAL_REQUEST_EXPIRED`
Required: No

## See Also
<a name="API_RenewalStatusFilter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/RenewalStatusFilter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/RenewalStatusFilter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/RenewalStatusFilter)
