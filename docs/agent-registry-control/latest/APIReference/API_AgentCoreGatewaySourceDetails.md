---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_AgentCoreGatewaySourceDetails.html
---

# AgentCoreGatewaySourceDetails

The source details for a registry record that was auto-detected from an Amazon Bedrock AgentCore Gateway resource.

## Contents
<a name="API_AgentCoreGatewaySourceDetails_Contents"></a>

 ** authorizerConfiguration **   <a name="agentregistrycontrol-Type-AgentCoreGatewaySourceDetails-authorizerConfiguration"></a>
The authorizer configuration for a registry. Exactly one member is set.
Type: [AuthorizerConfiguration](API_AuthorizerConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** authorizerType **   <a name="agentregistrycontrol-Type-AgentCoreGatewaySourceDetails-authorizerType"></a>
The type of authorizer configured on the AgentCore Gateway resource that the registry record was detected from.
Type: String
Required: No

 ** protocolType **   <a name="agentregistrycontrol-Type-AgentCoreGatewaySourceDetails-protocolType"></a>
The protocol type of the AgentCore Gateway resource that the registry record was detected from, for example `MCP`.
Type: String
Valid Values: `MCP`
Required: No

 ** workloadIdentityDetails **   <a name="agentregistrycontrol-Type-AgentCoreGatewaySourceDetails-workloadIdentityDetails"></a>
The workload identity details for the AgentCore Gateway resource. Present when the gateway has a workload identity configured.
Type: [WorkloadIdentityDetails](API_WorkloadIdentityDetails.md) object
Required: No

 ** workloadIdentityTemplateArn **   <a name="agentregistrycontrol-Type-AgentCoreGatewaySourceDetails-workloadIdentityTemplateArn"></a>
The Amazon Resource Name (ARN) of the IAM workload identity template associated with the AgentCore Gateway resource. Present when the gateway has a workload identity template configured. Otherwise, this field is absent.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Required: No

## See Also
<a name="API_AgentCoreGatewaySourceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/AgentCoreGatewaySourceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/AgentCoreGatewaySourceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/AgentCoreGatewaySourceDetails)
