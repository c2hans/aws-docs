---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_ChooseOneQuestion.html
---

# ChooseOneQuestion

A question that you ask Elemental Inference, which answers by choosing one of its options. You specify it in the chooseOne array of a question set.

## Contents
<a name="API_ChooseOneQuestion_Contents"></a>

 ** name **   <a name="elementalinference-Type-ChooseOneQuestion-name"></a>
A name for the question. The name must be unique among all the questions in the version, across all question types. The name can be up to 64 characters. It must start with a letter or an underscore, and can contain only the letters A-Z and a-z, the digits 0-9, and underscores.
Type: String
Pattern: `[A-Za-z_][A-Za-z0-9_]{0,63}`
Required: Yes

 ** options **   <a name="elementalinference-Type-ChooseOneQuestion-options"></a>
The options that Elemental Inference chooses from. You can specify from 2 to 26 options. The question counts as one item toward the limit of 100 scored items in a version, regardless of how many options it has.
Type: Array of [QuestionOption](API_QuestionOption.md) objects
Array Members: Minimum number of 2 items. Maximum number of 26 items.
Required: Yes

 ** question **   <a name="elementalinference-Type-ChooseOneQuestion-question"></a>
The text of the question. The text can be up to 256 bytes, encoded in UTF-8. It can contain letters in any language, combining marks, digits, spaces, and the following characters: `. , ? ! ' " ( ) - : ; / & %`, plus the curly apostrophe and quotation marks (U\+2019, U\+201C, and U\+201D).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\p{L}\p{M}\p{N} .,?!'"’“”()\-:;/&%]*`
Required: Yes

## See Also
<a name="API_ChooseOneQuestion_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/ChooseOneQuestion)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/ChooseOneQuestion)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/ChooseOneQuestion)
