---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_AcmUpdateSummary.html
---

# AcmUpdateSummary

ACM `UpdateSummary`, without its domain validation details.

## Contents
<a name="API_AcmUpdateSummary_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** RequestedAt **   <a name="ACM-Type-AcmUpdateSummary-RequestedAt"></a>
ACM `RequestedAt`: when the update was requested.
Type: Timestamp
Required: No

 ** Status **   <a name="ACM-Type-AcmUpdateSummary-Status"></a>
ACM `Status`: where the update is.
Type: String
Valid Values: `PENDING_DOMAIN_VALIDATION | SUCCESS | FAILED`
Required: No

 ** Type **   <a name="ACM-Type-AcmUpdateSummary-Type"></a>
ACM `Type`: what the update changes.
Type: String
Valid Values: `DOMAIN_VALIDATION_METHOD`
Required: No

 ** UpdatedAt **   <a name="ACM-Type-AcmUpdateSummary-UpdatedAt"></a>
ACM `UpdatedAt`: when the update's status last changed, as ACM reports it. This is the time ACM reports, not when the inventory read it.
Type: Timestamp
Required: No

## See Also
<a name="API_AcmUpdateSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/AcmUpdateSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/AcmUpdateSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/AcmUpdateSummary)
