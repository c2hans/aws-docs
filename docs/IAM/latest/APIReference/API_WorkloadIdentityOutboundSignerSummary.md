---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSignerSummary.html
---

# WorkloadIdentityOutboundSignerSummary

Contains information about one outbound signer of a workload identity provider.

This data type is used as a response element in the [ListWorkloadIdentityProviderOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListWorkloadIdentityProviderOutboundSigners.html) operation. It is the flat form of what [WorkloadIdentityOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSigners.html) reports per credential format, so `SignerType` tells you an entry's format and which member of `Configuration` is set.

## Contents
<a name="API_WorkloadIdentityOutboundSignerSummary_Contents"></a>

 ** SignerType **
The credential format of the signer. It is also the value you pass to [DisableWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DisableWorkloadIdentityProviderOutboundSigner.html) or [EnableWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableWorkloadIdentityProviderOutboundSigner.html) to act on the signers of that format.
Type: String
Valid Values: `X509 | JWT`
Required: Yes

 ** StartSigningTime **
The date and time, in ISO 8601 date-time format, when the signer starts or started signing. For JWT signers, this is when the provider was created.
Type: Timestamp
Required: Yes

 ** Configuration **
The signer's authority. The `X509` member is set for X.509 signers and the `Jwt` member for JWT signers.
Type: [WorkloadIdentityOutboundSignerDetailConfiguration](API_WorkloadIdentityOutboundSignerDetailConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** DiscoveryExpirationTime **
The date and time, in ISO 8601 date-time format, when the signer's trust material stops being published. Absent while the trust material remains published. Returned for X.509 signers only.
Type: Timestamp
Required: No

 ** EndSigningTime **
The date and time, in ISO 8601 date-time format, when the signer stops or stopped signing. Absent while there is no end to the signing window. Returned for X.509 signers only.
Type: Timestamp
Required: No

 ** SigningAlgorithm **
The JSON Web Signature (JWS) algorithm, `alg`, that the signer uses. Returned for JWT signers only.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `^[A-Z0-9_]+$`
Required: No

 ** Status **
The signer's status. IAM calculates it from the signer's times rather than storing it. The start time counts as inside the signing window and the end time as outside it. Returned for X.509 signers only.
+  `IN_TRANSITION` – Attached, but `StartSigningTime` has not arrived. IAM publishes the signer's trust material so that verifiers can obtain it before the signer starts signing.
+  `ACTIVE` – Signing new credentials. This is the only status that issues credentials.
+  `VALIDATING` – No longer signing, but IAM still publishes the signer's trust material, so credentials it issued still verify.
+  `INACTIVE` – Retired. The signer neither signs nor verifies.
Type: String
Valid Values: `IN_TRANSITION | ACTIVE | VALIDATING | INACTIVE`
Required: No

## See Also
<a name="API_WorkloadIdentityOutboundSignerSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityOutboundSignerSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityOutboundSignerSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityOutboundSignerSummary)
