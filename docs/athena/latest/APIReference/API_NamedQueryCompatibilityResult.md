---
source_url: https://docs.aws.amazon.com/athena/latest/APIReference/API_NamedQueryCompatibilityResult.html
---

# NamedQueryCompatibilityResult

The result of translating a named query to DuckDB.

## Contents
<a name="API_NamedQueryCompatibilityResult_Contents"></a>

 ** Confidence **   <a name="athena-Type-NamedQueryCompatibilityResult-Confidence"></a>
The confidence that the translated query is equivalent to the original query. Valid values are `NO_TRANSLATION_NEEDED`, `TRANSLATED_TO_TARGET_DIALECT`, and `TRANSLATION_NEEDS_HUMAN_REVIEW`.
Type: String
Valid Values: `NO_TRANSLATION_NEEDED | TRANSLATED_TO_TARGET_DIALECT | TRANSLATION_NEEDS_HUMAN_REVIEW`
Required: No

 ** Id **   <a name="athena-Type-NamedQueryCompatibilityResult-Id"></a>
The unique ID of the translation.
Type: String
Length Constraints: Fixed length of 38.
Pattern: `\S+`
Required: No

 ** ResultSummary **   <a name="athena-Type-NamedQueryCompatibilityResult-ResultSummary"></a>
A JSON-formatted summary of the translation, including any validation checks that were run and their results.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 8192.
Required: No

 ** Status **   <a name="athena-Type-NamedQueryCompatibilityResult-Status"></a>
The status of the translation. Valid values are `SUCCEEDED` and `FAILED`.
Type: String
Valid Values: `SUCCEEDED | FAILED`
Required: No

 ** TargetQuery **   <a name="athena-Type-NamedQueryCompatibilityResult-TargetQuery"></a>
The translated query string for DuckDB.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 262144.
Required: No

## See Also
<a name="API_NamedQueryCompatibilityResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/athena-2017-05-18/NamedQueryCompatibilityResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/NamedQueryCompatibilityResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/athena-2017-05-18/NamedQueryCompatibilityResult)
