---
source_url: https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_PolicyInformationProviderParameterType.html
---

# PolicyInformationProviderParameterType

Describes the type of an argument or result of a guardrail check or method.

## Contents
<a name="API_PolicyInformationProviderParameterType_Contents"></a>

 ** paramType **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderParameterType-paramType"></a>
The kind of value. Valid values:
string
A string.
integer
An integer.
long
A long integer.
bool
A Boolean value.
decimal
A decimal number.
set
A set of values of the type in `items`.
record
A record with the fields in `fields`.
Type: String
Valid Values: `string | integer | long | bool | decimal | set | record`
Required: Yes

 ** fields **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderParameterType-fields"></a>
The fields and their types, keyed by field name, when `parameterType` is `record`.
Type: String to [PolicyInformationProviderParameterType](API_PolicyInformationProviderParameterType.md) object map
Map Entries: Minimum number of 0 items. Maximum number of 35 items.
Required: No

 ** items **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderParameterType-items"></a>
The type of the elements, when `parameterType` is `set`.
Type: [PolicyInformationProviderParameterType](API_PolicyInformationProviderParameterType.md) object
Required: No

 ** required **   <a name="bedrockagentcorecontrol-Type-PolicyInformationProviderParameterType-required"></a>
The names of the fields that are always present, when `parameterType` is `record`.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 35 items.
Required: No

## See Also
<a name="API_PolicyInformationProviderParameterType_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderParameterType)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderParameterType)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/bedrock-agentcore-control-2023-06-05/PolicyInformationProviderParameterType)
