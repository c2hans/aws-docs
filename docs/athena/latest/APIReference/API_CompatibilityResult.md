---
source_url: https://docs.aws.amazon.com/athena/latest/APIReference/API_CompatibilityResult.html
---

# CompatibilityResult

The result of translating a query to DuckDB, and of validating the translated query, if performed.

## Contents
<a name="API_CompatibilityResult_Contents"></a>

 ** Confidence **   <a name="athena-Type-CompatibilityResult-Confidence"></a>
The confidence that the translated query is equivalent to the original query. Valid values are `NO_TRANSLATION_NEEDED`, `TRANSLATED_TO_TARGET_DIALECT`, and `TRANSLATION_NEEDS_HUMAN_REVIEW`.
Type: String
Valid Values: `NO_TRANSLATION_NEEDED | TRANSLATED_TO_TARGET_DIALECT | TRANSLATION_NEEDS_HUMAN_REVIEW`
Required: No

 ** Id **   <a name="athena-Type-CompatibilityResult-Id"></a>
The unique ID of the translation.
Type: String
Length Constraints: Fixed length of 38.
Pattern: `\S+`
Required: No

 ** ResultSummary **   <a name="athena-Type-CompatibilityResult-ResultSummary"></a>
A JSON-formatted summary of the validation, including execution and data validation checks, the checks that passed and failed, and the execution times of the original and translated queries.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 8192.
Required: No

 ** SourceQueryExecutionId **   <a name="athena-Type-CompatibilityResult-SourceQueryExecutionId"></a>
The ID of a previous query execution whose translation result was reused for this query, if any.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `\S+`
Required: No

 ** Status **   <a name="athena-Type-CompatibilityResult-Status"></a>
The status of the translation, and of the validation if one was run. Valid values are `SUCCEEDED` and `FAILED`.
Type: String
Valid Values: `SUCCEEDED | FAILED`
Required: No

 ** TargetQuery **   <a name="athena-Type-CompatibilityResult-TargetQuery"></a>
The translated query string for DuckDB.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 262144.
Required: No

 ** TargetQueryExecutionAttempts **   <a name="athena-Type-CompatibilityResult-TargetQueryExecutionAttempts"></a>
The IDs of all query executions that were attempted to validate the translated query on DuckDB. Present only when the translated query was validated.
Type: Array of strings
Array Members: Maximum number of 10 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `\S+`
Required: No

 ** TargetQueryExecutionId **   <a name="athena-Type-CompatibilityResult-TargetQueryExecutionId"></a>
The ID of the query execution that ran the translated query on DuckDB for validation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `\S+`
Required: No

## See Also
<a name="API_CompatibilityResult_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/athena-2017-05-18/CompatibilityResult)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/CompatibilityResult)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/athena-2017-05-18/CompatibilityResult)
