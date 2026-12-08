---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_PassthroughFunctionTarget.html
---

# PassthroughFunctionTarget

A target that invokes nothing. Elemental Inference evaluates your request expression, then evaluates your response expression against that result. If the function has no response expression, Elemental Inference stores the result of the request expression.

A passthrough function can't reference media.frames. It also needs no access role on the feed.

## Contents
<a name="API_PassthroughFunctionTarget_Contents"></a>

The members of this exception structure are context-dependent.

## See Also
<a name="API_PassthroughFunctionTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/PassthroughFunctionTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/PassthroughFunctionTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/PassthroughFunctionTarget)
