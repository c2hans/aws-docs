---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgenticPersonaConfiguration.html
---

# AgenticPersonaConfiguration

Describes an agentic persona configuration, which is a template of models, connectors, contexts, and enforced policies. When you create a WorkSpace with a persona configuration, the WorkSpace receives a copy of its settings.

## Contents
<a name="API_AgenticPersonaConfiguration_Contents"></a>

 ** AgentRuntimeId **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-AgentRuntimeId"></a>
The identifier of the agent runtime.
Type: String
Length Constraints: Minimum length of 8. Maximum length of 64.
Pattern: `^wsart-[0-9a-z]{2,58}$`
Required: Yes

 ** CreatedAt **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-CreatedAt"></a>
The time when the persona configuration was created.
Type: Timestamp
Required: Yes

 ** Id **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-Id"></a>
The identifier of the persona configuration.
Type: String
Length Constraints: Minimum length of 14. Maximum length of 64.
Pattern: `^wsapc-[0-9a-z]{8,58}$`
Required: Yes

 ** ModelIds **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-ModelIds"></a>
The identifiers of the models.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 25 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `^[a-z0-9][a-z0-9._:-]*$`
Required: Yes

 ** Name **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-Name"></a>
The name of the persona configuration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** AgentEnforcedPolicyId **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-AgentEnforcedPolicyId"></a>
The identifier of the agent-enforced policy.
Type: String
Length Constraints: Minimum length of 13. Maximum length of 64.
Pattern: `^wsae-[0-9a-z]{8,59}$`
Required: No

 ** AgenticConnectorIds **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-AgenticConnectorIds"></a>
The identifiers of the connectors.
Type: Array of strings
Array Members: Maximum number of 25 items.
Length Constraints: Minimum length of 10. Maximum length of 64.
Pattern: `^wsacn-[0-9a-z]{4,58}$`
Required: No

 ** AgenticContextIds **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-AgenticContextIds"></a>
The identifiers of the contexts.
Type: Array of strings
Array Members: Maximum number of 50 items.
Length Constraints: Minimum length of 15. Maximum length of 64.
Pattern: `^wsactx-[0-9a-z]{8,57}$`
Required: No

 ** Description **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-Description"></a>
The description of the persona configuration.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

 ** WorkspaceEnforcedPolicyId **   <a name="WorkSpaces-Type-AgenticPersonaConfiguration-WorkspaceEnforcedPolicyId"></a>
The identifier of the WorkSpace-enforced policy.
Type: String
Length Constraints: Minimum length of 13. Maximum length of 64.
Pattern: `^wsep-[0-9a-z]{8,59}$`
Required: No

## See Also
<a name="API_AgenticPersonaConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgenticPersonaConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgenticPersonaConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgenticPersonaConfiguration)
