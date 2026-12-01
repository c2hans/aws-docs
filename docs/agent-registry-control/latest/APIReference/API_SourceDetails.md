---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_SourceDetails.html
---

# SourceDetails

The details about the upstream source from which a registry record was detected. Exactly one member is populated, corresponding to the source type.

## Contents
<a name="API_SourceDetails_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** agentcoreGateway **   <a name="agentregistrycontrol-Type-SourceDetails-agentcoreGateway"></a>
The source details for a registry record that was auto-detected from an Amazon Bedrock AgentCore Gateway resource. Populated when the source type is `AWS::BedrockAgentCore::Gateway`.
Type: [AgentCoreGatewaySourceDetails](API_AgentCoreGatewaySourceDetails.md) object
Required: No

 ** agentcoreRuntime **   <a name="agentregistrycontrol-Type-SourceDetails-agentcoreRuntime"></a>
The source details for a registry record that was auto-detected from an Amazon Bedrock AgentCore Runtime resource. Populated when the source type is `AWS::BedrockAgentCore::Runtime`.
Type: [AgentCoreRuntimeSourceDetails](API_AgentCoreRuntimeSourceDetails.md) object
Required: No

 ** devopsAgentAgentSpace **   <a name="agentregistrycontrol-Type-SourceDetails-devopsAgentAgentSpace"></a>
The source details for a registry record that was auto-detected from an AWS DevOps Agent agent space. Populated when the source type is `AWS::DevOpsAgent::AgentSpace`.
Type: [DevOpsAgentAgentSpaceSourceDetails](API_DevOpsAgentAgentSpaceSourceDetails.md) object
Required: No

 ** eksDeployment **   <a name="agentregistrycontrol-Type-SourceDetails-eksDeployment"></a>
The source details for a registry record that was auto-detected from an Amazon Elastic Kubernetes Service (Amazon EKS) Deployment. Populated when the source type is `AWS::EKS::Deployment`.
Type: [EksDeploymentSourceDetails](API_EksDeploymentSourceDetails.md) object
Required: No

 ** quickAgent **   <a name="agentregistrycontrol-Type-SourceDetails-quickAgent"></a>
The source details for a registry record that was auto-detected from an Amazon Quick agent. Populated when the source type is `AWS::QuickSight::Agent`.
Type: [QuickAgentSourceDetails](API_QuickAgentSourceDetails.md) object
Required: No

## See Also
<a name="API_SourceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/SourceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/SourceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/SourceDetails)
