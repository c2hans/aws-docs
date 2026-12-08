---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_CustomQuestionsConfig.html
---

# CustomQuestionsConfig

The question sets that you ask Elemental Inference about the media in a contextual metadata output. You must specify at least one of shot or scene. They can reference the same version of the same question set.

## Contents
<a name="API_CustomQuestionsConfig_Contents"></a>

 ** scene **   <a name="elementalinference-Type-CustomQuestionsConfig-scene"></a>
The version of a question set to ask Elemental Inference about each scene.
Type: [QuestionSetReference](API_QuestionSetReference.md) object
Required: No

 ** shot **   <a name="elementalinference-Type-CustomQuestionsConfig-shot"></a>
The version of a question set to ask Elemental Inference about each shot.
Type: [QuestionSetReference](API_QuestionSetReference.md) object
Required: No

## See Also
<a name="API_CustomQuestionsConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/CustomQuestionsConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/CustomQuestionsConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/CustomQuestionsConfig)
