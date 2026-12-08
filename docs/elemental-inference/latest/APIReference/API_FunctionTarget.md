---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_FunctionTarget.html
---

# FunctionTarget

The destination for the request that a function builds. Specify exactly one member.

## Contents
<a name="API_FunctionTarget_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** bedrock **   <a name="elementalinference-Type-FunctionTarget-bedrock"></a>
Send the request to an Amazon Bedrock model.
Type: [BedrockFunctionTarget](API_BedrockFunctionTarget.md) object
Required: No

 ** passthrough **   <a name="elementalinference-Type-FunctionTarget-passthrough"></a>
Send the request nowhere. Use this target to reshape the metadata that Elemental Inference already produces, with no model invocation and no model charges.
Type: [PassthroughFunctionTarget](API_PassthroughFunctionTarget.md) object
Required: No

## See Also
<a name="API_FunctionTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/FunctionTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/FunctionTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/FunctionTarget)
