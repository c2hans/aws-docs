---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_UpdatePolicyInformationProviderConfiguration.html
---

# UpdatePolicyInformationProviderConfiguration

Specifies the configuration fields to change for a third-party guardrail provider. Fields that you omit keep their current values. To register a provider that isn't on the policy engine yet, specify `credentialProvider` in this object.

## Contents
<a name="API_UpdatePolicyInformationProviderConfiguration_Contents"></a>

 ** credentialProvider **   <a name="bedrockagentcorecontrol-Type-UpdatePolicyInformationProviderConfiguration-credentialProvider"></a>
The credential provider that the policy engine uses to call the provider. Specify the API key credential provider in AgentCore Identity that stores your provider API key.
Type: [PolicyInformationProviderCredentialProvider](API_PolicyInformationProviderCredentialProvider.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** url **   <a name="bedrockagentcorecontrol-Type-UpdatePolicyInformationProviderConfiguration-url"></a>
The provider URL to set. For a provider with a default URL (`CheckPoint`, `PromptSecurity`, or `Zscaler`), send an empty object to return to the default URL.
Type: [UpdatedPolicyInformationProviderUrl](API_UpdatedPolicyInformationProviderUrl.md) object
Required: No

## See Also
<a name="API_UpdatePolicyInformationProviderConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/UpdatePolicyInformationProviderConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/UpdatePolicyInformationProviderConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/UpdatePolicyInformationProviderConfiguration)
