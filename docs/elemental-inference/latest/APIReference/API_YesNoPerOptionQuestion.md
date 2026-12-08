---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_YesNoPerOptionQuestion.html
---

# YesNoPerOptionQuestion

A question that you ask Elemental Inference separately about each of its options. Elemental Inference answers yes or no for each option. Word the question so that it fits any of the options. For example, ask Is this overlay visible? with one option for each overlay. You specify it in the yesNoPerOption array of a question set.

## Contents
<a name="API_YesNoPerOptionQuestion_Contents"></a>

 ** name **   <a name="elementalinference-Type-YesNoPerOptionQuestion-name"></a>
A name for the question. The name must be unique among all the questions in the version, across all question types. The name can be up to 64 characters. It must start with a letter or an underscore, and can contain only the letters A-Z and a-z, the digits 0-9, and underscores.
Type: String
Pattern: `[A-Za-z_][A-Za-z0-9_]{0,63}`
Required: Yes

 ** options **   <a name="elementalinference-Type-YesNoPerOptionQuestion-options"></a>
The options that you ask the question about. You can specify from 1 to 50 options. Each option counts as one item toward the limit of 100 scored items in a version.
Type: Array of [QuestionOption](API_QuestionOption.md) objects
Array Members: Minimum number of 1 item. Maximum number of 50 items.
Required: Yes

 ** question **   <a name="elementalinference-Type-YesNoPerOptionQuestion-question"></a>
The text of the question. The text can be up to 256 bytes, encoded in UTF-8. It can contain letters in any language, combining marks, digits, spaces, and the following characters: `. , ? ! ' " ( ) - : ; / & %`, plus the curly apostrophe and quotation marks (U\+2019, U\+201C, and U\+201D).
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[\p{L}\p{M}\p{N} .,?!'"’“”()\-:;/&%]*`
Required: Yes

## See Also
<a name="API_YesNoPerOptionQuestion_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/YesNoPerOptionQuestion)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/YesNoPerOptionQuestion)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/YesNoPerOptionQuestion)
