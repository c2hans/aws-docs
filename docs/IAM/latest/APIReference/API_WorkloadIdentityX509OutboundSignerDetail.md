---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityX509OutboundSignerDetail.html
---

# WorkloadIdentityX509OutboundSignerDetail

Contains the read-only form of one X.509 outbound signer, as reported in the `X509` member of a [WorkloadIdentityOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSigners.html) object.

The times and the status say the same thing two ways. The times are authoritative, so you can always reconstruct the state by comparing them to the current time. `Status` is IAM's own reading of those times, so the common question of whether a signer is signing does not require the arithmetic.

## Contents
<a name="API_WorkloadIdentityX509OutboundSignerDetail_Contents"></a>

 ** Configuration **
The certificate authority that you attached, read back.
Type: [WorkloadIdentityPrivateCa](API_WorkloadIdentityPrivateCa.md) object
Required: No

 ** DiscoveryExpirationTime **
The date and time, in ISO 8601 date-time format, when the signer's trust material stops being published. Absent while the trust material stays published. Once set, it is later than `EndSigningTime`, because the trust material outlives the signing window so that credentials the signer already issued keep verifying until they expire.
Type: Timestamp
Required: No

 ** EndSigningTime **
The date and time, in ISO 8601 date-time format, when the signer stops or stopped signing. Absent while the signer has no scheduled end, which is the steady state. It is set once a rotation, a disable or a delete takes the signer out of service.
Type: Timestamp
Required: No

 ** StartSigningTime **
The date and time, in ISO 8601 date-time format, when the signer begins or began signing.
Type: Timestamp
Required: No

 ** Status **
The signer's status, which IAM derives from the signer's times rather than storing. For what each value means, see [WorkloadIdentityOutboundSignerSummary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSignerSummary.html).
Type: String
Valid Values: `IN_TRANSITION | ACTIVE | VALIDATING | INACTIVE`
Required: No

## See Also
<a name="API_WorkloadIdentityX509OutboundSignerDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityX509OutboundSignerDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityX509OutboundSignerDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityX509OutboundSignerDetail)
