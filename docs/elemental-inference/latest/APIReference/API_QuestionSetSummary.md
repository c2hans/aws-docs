---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_QuestionSetSummary.html
---

# QuestionSetSummary

Contains summary information about a question set. Used in the ListQuestionSets response.

## Contents
<a name="API_QuestionSetSummary_Contents"></a>

 ** arn **   <a name="elementalinference-Type-QuestionSetSummary-arn"></a>
The ARN of the question set.
Type: String
Required: Yes

 ** id **   <a name="elementalinference-Type-QuestionSetSummary-id"></a>
The ID of the question set.
Type: String
Pattern: `[a-z0-9]{19}`
Required: Yes

 ** name **   <a name="elementalinference-Type-QuestionSetSummary-name"></a>
The name of the question set.
Type: String
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9-_]{0,126}[a-zA-Z0-9])?`
Required: Yes

 ** latestVersion **   <a name="elementalinference-Type-QuestionSetSummary-latestVersion"></a>
The number of the highest version that you have published for this question set, even if you have since deleted that version. Elemental Inference doesn't return this property if you haven't published a version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`
Required: No

## See Also
<a name="API_QuestionSetSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/QuestionSetSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/QuestionSetSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/QuestionSetSummary)
