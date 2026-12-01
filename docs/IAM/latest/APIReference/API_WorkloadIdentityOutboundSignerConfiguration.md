---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityOutboundSignerConfiguration.html
---

# WorkloadIdentityOutboundSignerConfiguration

Contains the certificate authority of an X.509 outbound signer, as you specify it on the [CreateWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateWorkloadIdentityProviderOutboundSigner.html), [UpdateWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateWorkloadIdentityProviderOutboundSigner.html) and [DeleteWorkloadIdentityProviderOutboundSigner](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityProviderOutboundSigner.html) operations.

This data type is a union, and `X509` is its only member. There is no JWT member, because IAM manages JWT signing keys itself.

## Contents
<a name="API_WorkloadIdentityOutboundSignerConfiguration_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** X509 **
The AWS Private CA certificate authority of the X.509 signer.
Type: [WorkloadIdentityPrivateCa](API_WorkloadIdentityPrivateCa.md) object
Required: No

## See Also
<a name="API_WorkloadIdentityOutboundSignerConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityOutboundSignerConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityOutboundSignerConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityOutboundSignerConfiguration)
