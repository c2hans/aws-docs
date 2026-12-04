---
source_url: https://docs.aws.amazon.com/devopsagent/latest/APIReference/API_RegisteredAgentSpaceServiceDetails.html
---

# RegisteredAgentSpaceServiceDetails

Contains the configuration details for a service of type AgentSpace that has been registered.

## Contents
<a name="API_RegisteredAgentSpaceServiceDetails_Contents"></a>

 ** assumableRoleArn **   <a name="devopsagent-Type-RegisteredAgentSpaceServiceDetails-assumableRoleArn"></a>
The Amazon Resource Name (ARN) of the IAM role that AWS DevOps Agent assumes as this AgentSpace's identity when it calls linked AgentSpaces.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `arn:(aws|aws-cn|aws-us-gov):iam::\d{12}:role/[a-zA-Z0-9+=,.@_/-]+`
Required: Yes

## See Also
<a name="API_RegisteredAgentSpaceServiceDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/devops-agent-2026-01-01/RegisteredAgentSpaceServiceDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/devops-agent-2026-01-01/RegisteredAgentSpaceServiceDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/devops-agent-2026-01-01/RegisteredAgentSpaceServiceDetails)
