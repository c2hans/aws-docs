---
source_url: https://docs.aws.amazon.com/eks/latest/APIReference/API_WorkloadIdentityConfigResponse.html
---

# WorkloadIdentityConfigResponse

The workload identity configuration that's stored on an EKS Pod Identity association.

## Contents
<a name="API_WorkloadIdentityConfigResponse_Contents"></a>

 ** enabled **   <a name="AmazonEKS-Type-WorkloadIdentityConfigResponse-enabled"></a>
Whether workload identity is enabled for the association. When this value is `false`, the `templateArn` and `providerArn` values, if present, aren't in effect.
Type: Boolean
Required: No

 ** providerArn **   <a name="AmazonEKS-Type-WorkloadIdentityConfigResponse-providerArn"></a>
The Amazon Resource Name (ARN) of the IAM Workload Identity Provider that's stored on the association.
Type: String
Required: No

 ** templateArn **   <a name="AmazonEKS-Type-WorkloadIdentityConfigResponse-templateArn"></a>
The Amazon Resource Name (ARN) of the IAM workload identity template that's stored on the association.
Type: String
Required: No

## See Also
<a name="API_WorkloadIdentityConfigResponse_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/eks-2017-11-01/WorkloadIdentityConfigResponse)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/eks-2017-11-01/WorkloadIdentityConfigResponse)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/eks-2017-11-01/WorkloadIdentityConfigResponse)
