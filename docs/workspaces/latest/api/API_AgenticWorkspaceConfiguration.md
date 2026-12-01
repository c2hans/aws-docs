---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticWorkspaceConfiguration.html
---

# AgenticWorkspaceConfiguration

Describes the agentic configuration of a WorkSpace.

## Contents
<a name="API_AgenticWorkspaceConfiguration_Contents"></a>

 ** AgentRuntime **   <a name="WorkSpaces-Type-AgenticWorkspaceConfiguration-AgentRuntime"></a>
The agent runtime of the WorkSpace.
Type: [WorkspaceAgentRuntime](API_WorkspaceAgentRuntime.md) object
Required: Yes

 ** Models **   <a name="WorkSpaces-Type-AgenticWorkspaceConfiguration-Models"></a>
The models associated with the WorkSpace.
Type: Array of [WorkspaceModel](API_WorkspaceModel.md) objects
Array Members: Minimum number of 1 item. Maximum number of 25 items.
Required: Yes

 ** AgentEnforcedPolicy **   <a name="WorkSpaces-Type-AgenticWorkspaceConfiguration-AgentEnforcedPolicy"></a>
The agent-enforced policy associated with the WorkSpace. This field is absent if none is associated.
Type: [AgentEnforcedPolicyAssociation](API_AgentEnforcedPolicyAssociation.md) object
Required: No

 ** AgenticRuntimeState **   <a name="WorkSpaces-Type-AgenticWorkspaceConfiguration-AgenticRuntimeState"></a>
The health of the agent on the WorkSpace. This field isn't returned if the service can't get the agent's health.
Type: [AgenticRuntimeState](API_AgenticRuntimeState.md) object
Required: No

 ** Connectors **   <a name="WorkSpaces-Type-AgenticWorkspaceConfiguration-Connectors"></a>
The connectors associated with the WorkSpace.
Type: Array of [WorkspaceAgenticConnector](API_WorkspaceAgenticConnector.md) objects
Array Members: Minimum number of 0 items. Maximum number of 25 items.
Required: No

 ** Contexts **   <a name="WorkSpaces-Type-AgenticWorkspaceConfiguration-Contexts"></a>
The contexts associated with the WorkSpace.
Type: Array of [WorkspaceAgenticContext](API_WorkspaceAgenticContext.md) objects
Array Members: Minimum number of 0 items. Maximum number of 50 items.
Required: No

 ** WorkspaceEnforcedPolicy **   <a name="WorkSpaces-Type-AgenticWorkspaceConfiguration-WorkspaceEnforcedPolicy"></a>
The WorkSpace-enforced policy associated with the WorkSpace. This field is absent if none is associated.
Type: [WorkspaceEnforcedPolicyAssociation](API_WorkspaceEnforcedPolicyAssociation.md) object
Required: No

## See Also
<a name="API_AgenticWorkspaceConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticWorkspaceConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticWorkspaceConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticWorkspaceConfiguration)
