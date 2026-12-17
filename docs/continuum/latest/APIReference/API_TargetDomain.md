---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_TargetDomain.html
---

# TargetDomain

Represents an target domain.

## Contents
<a name="API_TargetDomain_Contents"></a>

 ** domainName **   <a name="continuum-Type-TargetDomain-domainName"></a>
Name of the registered target domain.
Type: String
Required: Yes

 ** targetDomainId **   <a name="continuum-Type-TargetDomain-targetDomainId"></a>
Unique identifier of the target domain.
Type: String
Required: Yes

 ** createdAt **   <a name="continuum-Type-TargetDomain-createdAt"></a>
Timestamp when the target domain was registered.
Type: Timestamp
Required: No

 ** verificationDetails **   <a name="continuum-Type-TargetDomain-verificationDetails"></a>
Verification details to verify registered target domain.
Type: [TargetDomainVerificationDetails](API_TargetDomainVerificationDetails.md) object
Required: No

 ** verificationStatus **   <a name="continuum-Type-TargetDomain-verificationStatus"></a>
Current verification status of the registered target domain.
Type: String
Valid Values: `PENDING | VERIFIED | FAILED | UNREACHABLE`
Required: No

 ** verificationStatusReason **   <a name="continuum-Type-TargetDomain-verificationStatusReason"></a>
Reason for the current target domain verification status.
Type: String
Required: No

 ** verifiedAt **   <a name="continuum-Type-TargetDomain-verifiedAt"></a>
Timestamp when the target domain was last successfully verified.
Type: Timestamp
Required: No

## See Also
<a name="API_TargetDomain_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/TargetDomain)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/TargetDomain)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/TargetDomain)
