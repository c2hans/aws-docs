---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_PolicyInformationProviderConfiguration.html
---

# PolicyInformationProviderConfiguration

Describes a guardrail provider registered on a policy engine. It includes the credential provider, the URL through which the policy engine calls the provider, the provider settings, and the checks that the provider offers.

## Contents
<a name="API_PolicyInformationProviderConfiguration_Contents"></a>

 ** credentialProvider **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderConfiguration-credentialProvider"></a>
The credential provider that the policy engine uses to call the provider. It is one of the following:
+ For a third-party provider, the API key credential provider that stores your provider API key.
+ For the built-in `BedrockGuardrails` provider, IAM. The policy engine calls Amazon Bedrock Guardrails with AWS credentials instead of a credential provider.
Type: [PolicyInformationProviderCredentialProvider](API_PolicyInformationProviderCredentialProvider.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** providerCapabilities **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderConfiguration-providerCapabilities"></a>
The checks that the provider offers, keyed by check name, such as `CheckPoint::PromptAttack`. Policies call these checks in a guardrails condition block.
Type: String to [PolicyInformationProviderCapability](API_PolicyInformationProviderCapability.md) object map
Map Entries: Minimum number of 0 items. Maximum number of 20 items.
Key Length Constraints: Minimum length of 1. Maximum length of 256.
Key Pattern: `[A-Za-z_][A-Za-z0-9_]*(?:::[A-Za-z_][A-Za-z0-9_]*)+`
Required: Yes

 ** settings **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderConfiguration-settings"></a>
The provider settings, keyed by setting name, including `windowSize`. You can't change these settings.
Type: String to JSON value map
Map Entries: Minimum number of 0 items. Maximum number of 10 items.
Key Length Constraints: Minimum length of 1. Maximum length of 64.
Key Pattern: `[a-z][A-Za-z0-9]*`
Required: Yes

 ** url **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderConfiguration-url"></a>
The URL through which the policy engine calls the provider. If you didn't specify a URL, the policy engine uses the provider's default URL.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `https://(?:[A-Za-z0-9.-]+|\[[0-9A-Fa-f:.]+\])(?::[0-9]+)?(?:[/?#]\S*)?`
Required: Yes

## See Also
<a name="API_PolicyInformationProviderConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderConfiguration)
