---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_BedrockFunctionTarget.html
---

# BedrockFunctionTarget

An Amazon Bedrock model to invoke. Elemental Inference invokes the model in your account by assuming the feed's access role, so a feed that runs this function must specify an accessRoleArn. The invocation is subject to your Amazon Bedrock quotas and appears on your bill.

## Contents
<a name="API_BedrockFunctionTarget_Contents"></a>

 ** api **   <a name="elementalinference-Type-BedrockFunctionTarget-api"></a>
The Amazon Bedrock API to call. The only valid value is INVOKE\_MODEL.
Type: String
Valid Values: `INVOKE_MODEL`
Required: Yes

 ** model **   <a name="elementalinference-Type-BedrockFunctionTarget-model"></a>
The model to invoke. Specify one of the following:
+ A model ID.
+ An inference profile ID.
+ The ARN of a custom model.
+ The ARN of a provisioned model.
Elemental Inference invokes the model in the Region of the feed. To use a model in other Regions, specify a cross-Region inference profile ID. A custom or provisioned model must be in the Region of the feed.
The request expression must produce a request body that this model accepts, and the model must accept the kind of media that the request expression references. For example, a text-only model can't accept a request that references media.frames.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `([a-z0-9-]{1,63}[.][a-z0-9-.:]{1,76}|arn:aws:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:(custom-model|provisioned-model)/.+)`
Required: Yes

## See Also
<a name="API_BedrockFunctionTarget_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/BedrockFunctionTarget)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/BedrockFunctionTarget)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/BedrockFunctionTarget)
