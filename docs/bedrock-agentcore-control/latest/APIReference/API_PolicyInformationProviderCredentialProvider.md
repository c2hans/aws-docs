---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_PolicyInformationProviderCredentialProvider.html
---

# PolicyInformationProviderCredentialProvider

Specifies the credential provider that a policy engine uses to call a guardrail provider.

## Contents
<a name="API_PolicyInformationProviderCredentialProvider_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** apiKey **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderCredentialProvider-apiKey"></a>
An API key credential provider in AgentCore Identity that stores your provider API key. Use it for every third-party provider.
Type: [PolicyInformationProviderApiKeyCredentialProvider](API_PolicyInformationProviderApiKeyCredentialProvider.md) object
Required: No

 ** iam **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderCredentialProvider-iam"></a>
The policy engine calls the provider with AWS credentials instead of a credential provider. Only the built-in `BedrockGuardrails` provider reports this value, and you can't specify it in a request.
Type: [PolicyInformationProviderIamCredentials](API_PolicyInformationProviderIamCredentials.md) object
Required: No

## See Also
<a name="API_PolicyInformationProviderCredentialProvider_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderCredentialProvider)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderCredentialProvider)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderCredentialProvider)
