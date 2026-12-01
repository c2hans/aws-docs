---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_EksDeploymentSourceDetails.html
---

# EksDeploymentSourceDetails

The source details for a registry record that was auto-detected from an Amazon Elastic Kubernetes Service (Amazon EKS) Deployment.

## Contents
<a name="API_EksDeploymentSourceDetails_Contents"></a>

 ** clusterArn **   <a name="agentregistrycontrol-Type-EksDeploymentSourceDetails-clusterArn"></a>
The Amazon Resource Name (ARN) of the Amazon Elastic Kubernetes Service (Amazon EKS) cluster that runs the Deployment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws(-[^:]+)?:eks:[a-z0-9-]+:[0-9]{12}:cluster/[0-9A-Za-z][A-Za-z0-9_-]{0,99}`
Required: Yes

 ** deploymentName **   <a name="agentregistrycontrol-Type-EksDeploymentSourceDetails-deploymentName"></a>
The name of the Kubernetes Deployment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 253.
Required: Yes

 ** namespace **   <a name="agentregistrycontrol-Type-EksDeploymentSourceDetails-namespace"></a>
The Kubernetes namespace of the Deployment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Required: Yes

 ** workloadType **   <a name="agentregistrycontrol-Type-EksDeploymentSourceDetails-workloadType"></a>
The value of the `agent-registry.amazonaws.com/workload-type` label on the Deployment. The registry record type is derived from this value.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Required: Yes

 ** serviceAccountName **   <a name="agentregistrycontrol-Type-EksDeploymentSourceDetails-serviceAccountName"></a>
The Kubernetes service account that the Deployment's pods run as. Absent when the pod template does not set one, in which case the pods run as the namespace's default service account.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 253.
Required: No

 ** workloadIdentityTemplateArn **   <a name="agentregistrycontrol-Type-EksDeploymentSourceDetails-workloadIdentityTemplateArn"></a>
The Amazon Resource Name (ARN) of the IAM workload identity template of the Amazon EKS Pod Identity association for the Deployment's service account. Absent when the service account has no association, the association has no template, or its workload identity is disabled.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Required: No

## See Also
<a name="API_EksDeploymentSourceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/EksDeploymentSourceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/EksDeploymentSourceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/EksDeploymentSourceDetails)
