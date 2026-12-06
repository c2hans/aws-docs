---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_AcmRenewalSummary.html
---

# AcmRenewalSummary

Contains the renewal status of an ACM certificate, as ACM reports it in `RenewalSummary`, without the domain validation details.

## Contents
<a name="API_AcmRenewalSummary_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** RenewalStatus **   <a name="ACM-Type-AcmRenewalSummary-RenewalStatus"></a>
ACM `RenewalStatus`: where the renewal is.
Type: String
Valid Values: `PENDING_AUTO_RENEWAL | PENDING_VALIDATION | SUCCESS | FAILED`
Required: Yes

 ** UpdatedAt **   <a name="ACM-Type-AcmRenewalSummary-UpdatedAt"></a>
ACM `UpdatedAt`: when the renewal status last changed, as ACM reports it. This is the time ACM reports, not when the inventory read it.
Type: Timestamp
Required: Yes

 ** RenewalStatusReason **   <a name="ACM-Type-AcmRenewalSummary-RenewalStatusReason"></a>
ACM `RenewalStatusReason`: why the renewal failed. Present only when ACM reports one.
Type: String
Valid Values: `NO_AVAILABLE_CONTACTS | ADDITIONAL_VERIFICATION_REQUIRED | DOMAIN_NOT_ALLOWED | INVALID_PUBLIC_DOMAIN | DOMAIN_VALIDATION_DENIED | CAA_ERROR | PCA_LIMIT_EXCEEDED | PCA_INVALID_ARN | PCA_INVALID_STATE | PCA_REQUEST_FAILED | PCA_NAME_CONSTRAINTS_VALIDATION | PCA_RESOURCE_NOT_FOUND | PCA_INVALID_ARGS | PCA_INVALID_DURATION | PCA_ACCESS_DENIED | SLR_NOT_FOUND | OTHER`
Required: No

## See Also
<a name="API_AcmRenewalSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/AcmRenewalSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/AcmRenewalSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/AcmRenewalSummary)
