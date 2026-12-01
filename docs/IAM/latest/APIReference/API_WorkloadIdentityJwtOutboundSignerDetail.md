---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityJwtOutboundSignerDetail.html
---

# WorkloadIdentityJwtOutboundSignerDetail

Contains the read-only form of one JWT outbound signer, as reported in the `Jwt` member of a [WorkloadIdentityOutboundSigners](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSigners.html) object.

IAM creates these keys with the provider and rotates them on its own schedule, so you attach nothing here. What you read back is which algorithm each key signs under, and since when.

This data type carries no status and no retirement times, unlike the X.509 signer detail, because these keys are never disabled, deleted or scheduled to stop. Every key reported is signing.

## Contents
<a name="API_WorkloadIdentityJwtOutboundSignerDetail_Contents"></a>

 ** Configuration **
The key's own configuration.
Type: [WorkloadIdentityJwtSignerConfiguration](API_WorkloadIdentityJwtSignerConfiguration.md) object
Required: No

 ** SigningAlgorithm **
The JSON Web Signature (JWS) algorithm, `alg`, that the key signs under. It matches both the `alg` header of the credentials this key issues and the `alg` of its JWKS entry.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `^[A-Z0-9_]+$`
Required: No

 ** StartSigningTime **
The date and time, in ISO 8601 date-time format, when the provider was created. These keys sign from the moment the provider exists, with no propagation wait.
Type: Timestamp
Required: No

## See Also
<a name="API_WorkloadIdentityJwtOutboundSignerDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityJwtOutboundSignerDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityJwtOutboundSignerDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityJwtOutboundSignerDetail)
