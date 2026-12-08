---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_QuestionSetReference.html
---

# QuestionSetReference

Identifies one version of a question set. You specify it in CustomQuestionsConfig.

## Contents
<a name="API_QuestionSetReference_Contents"></a>

 ** questionSetId **   <a name="elementalinference-Type-QuestionSetReference-questionSetId"></a>
The ID of the question set. The question set must be in your account.
Type: String
Pattern: `[a-z0-9]{19}`
Required: Yes

 ** version **   <a name="elementalinference-Type-QuestionSetReference-version"></a>
The version of the question set: DRAFT or the number of a published version. The version must exist.
If you specify DRAFT, the output uses the current DRAFT questions and picks up changes that you make later by using UpdateQuestionSet. To keep the questions for the output fixed, specify a published version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`
Required: Yes

## See Also
<a name="API_QuestionSetReference_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/QuestionSetReference)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/QuestionSetReference)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/QuestionSetReference)
