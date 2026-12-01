---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AgentContextSummary.html
---

# AgentContextSummary

Condensed representation of an agent context for ListAgentContexts.

## Contents
<a name="API_AgentContextSummary_Contents"></a>

 ** id **   <a name="context-Type-AgentContextSummary-id"></a>
The agent context's opaque ID.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** updatedAt **   <a name="context-Type-AgentContextSummary-updatedAt"></a>
When the resource last changed. Equal to `createdAt` until the first update.
Type: Timestamp
Required: Yes

 ** arn **   <a name="context-Type-AgentContextSummary-arn"></a>
The agent context's ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:agent-context/[a-z0-9]+(-[a-z0-9]+)*`
Required: No

 ** createdAt **   <a name="context-Type-AgentContextSummary-createdAt"></a>
The date and time when the agent context was created.
Type: Timestamp
Required: No

 ** description **   <a name="context-Type-AgentContextSummary-description"></a>
A human-readable description. Absent when none was set.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `\P{Cc}*`
Required: No

 ** name **   <a name="context-Type-AgentContextSummary-name"></a>
The agent context's friendly name.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 63.
Pattern: `[a-zA-Z][a-zA-Z0-9-]*`
Required: No

 ** status **   <a name="context-Type-AgentContextSummary-status"></a>
The agent context's lifecycle status.
Valid values:
+  `CREATING` - The agent context is being created.
+  `ACTIVE` - The agent context is ready to use.
+  `UPDATING` - The agent context is being updated.
+  `DELETING` - The agent context is being deleted.
+  `FAILED` - The agent context failed.
Type: String
Valid Values: `CREATING | ACTIVE | UPDATING | DELETING | FAILED`
Required: No

 ** workforceSignInConfig **   <a name="context-Type-AgentContextSummary-workforceSignInConfig"></a>
How your employees sign in to this agent context's MCP server through your identity provider (workforce sign-in). `status` reads ENABLED while a sign-in URL is stored, DISABLED otherwise.
Type: [WorkforceSignInConfig](API_WorkforceSignInConfig.md) object
Required: No

## See Also
<a name="API_AgentContextSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AgentContextSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AgentContextSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AgentContextSummary)
