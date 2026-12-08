---
source_url: https://docs.aws.amazon.com/elemental-inference/latest/APIReference/API_QuestionOption.html
---

# QuestionOption

An option in a yesNoPerOption question or a chooseOne question.

## Contents
<a name="API_QuestionOption_Contents"></a>

 ** name **   <a name="elementalinference-Type-QuestionOption-name"></a>
A name for the option. The name must be unique among the options of the question. The name can be up to 64 characters. It must start with a letter or an underscore, and can contain only the letters A-Z and a-z, the digits 0-9, and underscores.
Type: String
Pattern: `[A-Za-z_][A-Za-z0-9_]{0,63}`
Required: Yes

 ** text **   <a name="elementalinference-Type-QuestionOption-text"></a>
The text of the option. The text must be unique among the options of the question, ignoring case. The text can be up to 16 bytes, encoded in UTF-8. It can contain the same characters as the text of a question.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 16.
Pattern: `[\p{L}\p{M}\p{N} .,?!'"’“”()\-:;/&%]*`
Required: Yes

## See Also
<a name="API_QuestionOption_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/elementalinference-2018-11-14/QuestionOption)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/elementalinference-2018-11-14/QuestionOption)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/elementalinference-2018-11-14/QuestionOption)
