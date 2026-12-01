---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_AgentEnforcedPolicy.html
---

# AgentEnforcedPolicy

Describes an agent-enforced policy.

## Contents
<a name="API_AgentEnforcedPolicy_Contents"></a>

 ** CreatedAt **   <a name="WorkSpaces-Type-AgentEnforcedPolicy-CreatedAt"></a>
The time when the agent-enforced policy was created.
Type: Timestamp
Required: Yes

 ** Id **   <a name="WorkSpaces-Type-AgentEnforcedPolicy-Id"></a>
The identifier of the agent-enforced policy.
Type: String
Length Constraints: Minimum length of 13. Maximum length of 64.
Pattern: `^wsae-[0-9a-z]{8,59}$`
Required: Yes

 ** Name **   <a name="WorkSpaces-Type-AgentEnforcedPolicy-Name"></a>
The name of the agent-enforced policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** Owner **   <a name="WorkSpaces-Type-AgentEnforcedPolicy-Owner"></a>
The owner of the agent-enforced policy:
+  `SELF` – Your account owns the policy.
+  `AMAZON` – Amazon owns the policy. You can use it, but you can't change or delete it.
Type: String
Valid Values: `SELF | AMAZON`
Required: Yes

 ** PolicyBody **   <a name="WorkSpaces-Type-AgentEnforcedPolicy-PolicyBody"></a>
Specifies the policy document, in JSON format, that defines the enforced policy. It can be up to 65,536 characters long.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 65536.
Pattern: `^[^\x00-\x08\x0B\x0C\x0E-\x1F]+$`
Required: Yes

## See Also
<a name="API_AgentEnforcedPolicy_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/AgentEnforcedPolicy)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/AgentEnforcedPolicy)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/AgentEnforcedPolicy)
