---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_PolicyInformationProviderCapability.html
---

# PolicyInformationProviderCapability

Describes a check that a guardrail provider offers: the arguments that it takes, the type of its result, and the methods that you can call on the result.

## Contents
<a name="API_PolicyInformationProviderCapability_Contents"></a>

 ** argumentTypes **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderCapability-argumentTypes"></a>
The types of the arguments that the check takes, in order. For example, `CheckPoint::Custom` takes a profile name as a string, followed by the content to assess as a set.
Type: Array of [PolicyInformationProviderParameterType](API_PolicyInformationProviderParameterType.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: Yes

 ** outputType **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderCapability-outputType"></a>
The type of the result that the check returns.
Type: [PolicyInformationProviderParameterType](API_PolicyInformationProviderParameterType.md) object
Required: Yes

 ** availableMethods **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderCapability-availableMethods"></a>
The methods that you can call on the result of the check, keyed by method name. For example, `CheckPoint::Custom` offers `allowed`, and checks with categories offer aggregations such as `maxConfidenceScore` and `count`.
Type: String to [PolicyInformationProviderMethod](API_PolicyInformationProviderMethod.md) object map
Map Entries: Minimum number of 0 items. Maximum number of 20 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[A-Za-z_][A-Za-z0-9_]*`
Required: No

## See Also
<a name="API_PolicyInformationProviderCapability_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderCapability)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderCapability)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderCapability)
