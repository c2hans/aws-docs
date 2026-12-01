---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_PolicyInformationProviderMethod.html
---

# PolicyInformationProviderMethod

Describes a method that you can call on the result of a guardrail check. Methods include `allowed`, which reports whether a profile check allows the content, and the aggregations `maxConfidenceScore`, `minConfidenceScore`, `count`, and `categories`. For more information, see [Aggregations](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-third-party-guardrails-policies.html#policy-3p-aggregations).

## Contents
<a name="API_PolicyInformationProviderMethod_Contents"></a>

 ** argumentTypes **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderMethod-argumentTypes"></a>
The types of the arguments that the method takes, in order. The list is empty when the method takes no arguments.
Type: Array of [PolicyInformationProviderParameterType](API_PolicyInformationProviderParameterType.md) objects
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Required: Yes

 ** inputType **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderMethod-inputType"></a>
The type of the value that the method is called on.
Type: [PolicyInformationProviderParameterType](API_PolicyInformationProviderParameterType.md) object
Required: Yes

 ** outputType **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderMethod-outputType"></a>
The type of the value that the method returns.
Type: [PolicyInformationProviderParameterType](API_PolicyInformationProviderParameterType.md) object
Required: Yes

## See Also
<a name="API_PolicyInformationProviderMethod_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderMethod)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderMethod)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderMethod)
