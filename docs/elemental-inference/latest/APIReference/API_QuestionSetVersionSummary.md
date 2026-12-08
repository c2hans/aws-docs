---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_QuestionSetVersionSummary.html
---

# QuestionSetVersionSummary

Contains summary information about one version of a question set. Used in the ListQuestionSetVersions response.

## Contents
<a name="API_QuestionSetVersionSummary_Contents"></a>

 ** lastModifiedAt **   <a name="elementalinference-Type-QuestionSetVersionSummary-lastModifiedAt"></a>
For DRAFT, the time when you created the question set or last updated DRAFT. For a published version, the time when you published it.
Type: Timestamp
Required: Yes

 ** sha256 **   <a name="elementalinference-Type-QuestionSetVersionSummary-sha256"></a>
The SHA-256 hash of this version, as 64 lowercase hexadecimal characters. The hash covers the name of the question set and its questions at this version.
Type: String
Pattern: `[a-f0-9]{64}`
Required: Yes

 ** version **   <a name="elementalinference-Type-QuestionSetVersionSummary-version"></a>
The version: DRAFT or the number of a published version.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 10.
Pattern: `(DRAFT|[1-9][0-9]*)`
Required: Yes

 ** description **   <a name="elementalinference-Type-QuestionSetVersionSummary-description"></a>
The description that you specified when you published this version. Elemental Inference doesn't return this property for DRAFT, or for a version that you published without a description.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\w \-\.',@:;]*`
Required: No

## See Also
<a name="API_QuestionSetVersionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/QuestionSetVersionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/QuestionSetVersionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/QuestionSetVersionSummary)
