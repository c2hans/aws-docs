---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_UpdatedPolicyInformationProviderUrl.html
---

# UpdatedPolicyInformationProviderUrl

A new URL for a third-party guardrail provider. For a provider with a default URL (`CheckPoint`, `PromptSecurity`, or `Zscaler`), send an empty object to return to the default URL.

## Contents
<a name="API_UpdatedPolicyInformationProviderUrl_Contents"></a>

 ** optionalValue **   <a name="bedrockagentcorecontrol-Type-UpdatedPolicyInformationProviderUrl-optionalValue"></a>
The URL of your provider endpoint. For a provider with a default URL (`CheckPoint`, `PromptSecurity`, or `Zscaler`), omit this field to return to the default URL. The URL must use HTTPS and must not include a port, and its host name must match the provider:
CheckPoint
 `api.lakera.ai`
Netskope
A subdomain of `goskope.com`
PromptSecurity
A subdomain of `prompt.security`
Rubrik
A Rubrik Agent Cloud webhook host name, such as `webhooks.air-prod.predibase.com`
Zscaler
 `api.zseclipse.net` or a regional host name such as `api.us1.zseclipse.net`
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://(?:[A-Za-z0-9.-]+|\[[0-9A-Fa-f:.]+\])(?::[0-9]+)?(?:[/?#]\S*)?`
Required: No

## See Also
<a name="API_UpdatedPolicyInformationProviderUrl_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/UpdatedPolicyInformationProviderUrl)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/UpdatedPolicyInformationProviderUrl)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/UpdatedPolicyInformationProviderUrl)
