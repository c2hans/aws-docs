---
source_url: https://docs.aws.amazon.com/eks/latest/APIReference/API_WorkloadIdentityConfigRequest.html
---

# WorkloadIdentityConfigRequest

The workload identity configuration for an EKS Pod Identity association.

## Contents
<a name="API_WorkloadIdentityConfigRequest_Contents"></a>

 ** enabled **   <a name="AmazonEKS-Type-WorkloadIdentityConfigRequest-enabled"></a>
Whether workload identity is enabled for the association. This value is required when you include `workloadIdentityConfig` in a create request. When you update an association, omit this value to keep the current value.
Type: Boolean
Required: No

 ** providerArn **   <a name="AmazonEKS-Type-WorkloadIdentityConfigRequest-providerArn"></a>
The Amazon Resource Name (ARN) of the IAM Workload Identity Provider to use for the association. The provider is the authority that issues the workload's identity context. It can be in the same AWS account as the cluster, or it can be an organization-level provider. Provide `providerArn` and `templateArn` together.
Type: String
Required: No

 ** templateArn **   <a name="AmazonEKS-Type-WorkloadIdentityConfigRequest-templateArn"></a>
The Amazon Resource Name (ARN) of the IAM workload identity template to use for the association. The template defines how attested facts about the workload, such as its Kubernetes namespace, service account, and Pod, are rendered into the workload's SPIFFE ID. The template's policy defines the attestation that a Pod must satisfy to receive a workload identity.
The template must be in the same AWS account as the cluster. Provide `templateArn` and `providerArn` together.
Type: String
Required: No

## See Also
<a name="API_WorkloadIdentityConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/eks-2017-11-01/WorkloadIdentityConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/eks-2017-11-01/WorkloadIdentityConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/eks-2017-11-01/WorkloadIdentityConfigRequest)
