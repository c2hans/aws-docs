---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSignerDetailConfiguration.html
---

# WorkloadIdentityOutboundSignerDetailConfiguration

Contains the authority of a listed outbound signer.

This data type is a union: only one member is set, and `SignerType` on the enclosing [WorkloadIdentityOutboundSignerSummary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSignerSummary.html) says which one.

## Contents
<a name="API_WorkloadIdentityOutboundSignerDetailConfiguration_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** Jwt **
The IAM-managed signing key of the signer. Set when `SignerType` is `JWT`.
Type: [WorkloadIdentityJwtSignerConfiguration](API_WorkloadIdentityJwtSignerConfiguration.md) object
Required: No

 ** X509 **
The AWS Private CA certificate authority of the signer. Set when `SignerType` is `X509`.
Type: [WorkloadIdentityPrivateCa](API_WorkloadIdentityPrivateCa.md) object
Required: No

## See Also
<a name="API_WorkloadIdentityOutboundSignerDetailConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityOutboundSignerDetailConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityOutboundSignerDetailConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityOutboundSignerDetailConfiguration)
