---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_CreatePolicyInformationProviderConfiguration.html
---

# CreatePolicyInformationProviderConfiguration

Specifies a third-party guardrail provider to register when you create a policy engine. It includes the API key credential provider that stores your provider API key and, optionally, the URL of your provider endpoint.

## Contents
<a name="API_CreatePolicyInformationProviderConfiguration_Contents"></a>

 ** credentialProvider **   <a name="bedrockagentcorecontrol-Type-CreatePolicyInformationProviderConfiguration-credentialProvider"></a>
The credential provider that the policy engine uses to call the provider. Specify the API key credential provider in AgentCore Identity that stores your provider API key.
Type: [PolicyInformationProviderCredentialProvider](API_PolicyInformationProviderCredentialProvider.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** url **   <a name="bedrockagentcorecontrol-Type-CreatePolicyInformationProviderConfiguration-url"></a>
The URL of your provider endpoint. If you omit it, `CheckPoint`, `PromptSecurity`, and `Zscaler` use their default URL. Netskope and Rubrik have no default URL, so you must specify it. The URL must use HTTPS and must not include a port. Its host name must match the provider:
CheckPoint
 `https://api.lakera.ai`, which is also the default.
Netskope
The API URL of your Netskope tenant, `https://tenant.goskope.com/api/v2`. Required.
PromptSecurity
The regional host name of your Prompt Security tenant, `https://region.prompt.security`. The default is `https://useast.prompt.security`.
Rubrik
The moderation webhook URL of your Rubrik Agent Cloud tenant, on a host name such as `webhooks.air-prod.predibase.com`. Required.
Zscaler
 `https://api.zseclipse.net`, which is the default, or a regional host name such as `https://api.us1.zseclipse.net`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://(?:[A-Za-z0-9.-]+|\[[0-9A-Fa-f:.]+\])(?::[0-9]+)?(?:[/?#]\S*)?`
Required: No

## See Also
<a name="API_CreatePolicyInformationProviderConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/CreatePolicyInformationProviderConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/CreatePolicyInformationProviderConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/CreatePolicyInformationProviderConfiguration)
