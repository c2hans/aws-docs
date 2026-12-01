---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_UpdatedPolicyInformationProviderConfiguration.html
---

# UpdatedPolicyInformationProviderConfiguration

An update to one third-party guardrail provider on a policy engine. To register the provider or change its configuration, set the `providerConfiguration` field of this object. To remove the provider from the policy engine, send an empty object.

## Contents
<a name="API_UpdatedPolicyInformationProviderConfiguration_Contents"></a>

 ** providerConfiguration **   <a name="bedrockagentcorecontrol-Type-UpdatedPolicyInformationProviderConfiguration-providerConfiguration"></a>
The configuration fields to set for the provider. Omit this field to remove the provider from the policy engine.
Type: [UpdatePolicyInformationProviderConfiguration](API_UpdatePolicyInformationProviderConfiguration.md) object
Required: No

## See Also
<a name="API_UpdatedPolicyInformationProviderConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/UpdatedPolicyInformationProviderConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/UpdatedPolicyInformationProviderConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/UpdatedPolicyInformationProviderConfiguration)
