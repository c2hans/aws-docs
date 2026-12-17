---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_TargetDomainVerificationDetails.html
---

# TargetDomainVerificationDetails

Verification details to verify registered target domain.

## Contents
<a name="API_TargetDomainVerificationDetails_Contents"></a>

 ** dnsTxt **   <a name="continuum-Type-TargetDomainVerificationDetails-dnsTxt"></a>
Represents dns txt verification details.
Type: [TargetDomainDnsVerification](API_TargetDomainDnsVerification.md) object
Required: No

 ** httpRoute **   <a name="continuum-Type-TargetDomainVerificationDetails-httpRoute"></a>
Represents http route verification details.
Type: [TargetDomainHttpVerification](API_TargetDomainHttpVerification.md) object
Required: No

 ** method **   <a name="continuum-Type-TargetDomainVerificationDetails-method"></a>
Type of domain ownership verification method.
Type: String
Valid Values: `DNS_TXT | HTTP_ROUTE | PRIVATE_VPC`
Required: No

## See Also
<a name="API_TargetDomainVerificationDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/TargetDomainVerificationDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/TargetDomainVerificationDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/TargetDomainVerificationDetails)
