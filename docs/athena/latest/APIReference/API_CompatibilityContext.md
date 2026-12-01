---
source_url: https://docs.aws.amazon.com/athena/latest/APIReference/API_CompatibilityContext.html
---

# CompatibilityContext

Identifies the original query that a DuckDB query was translated from as part of a compatibility validation.

## Contents
<a name="API_CompatibilityContext_Contents"></a>

 ** Id **   <a name="athena-Type-CompatibilityContext-Id"></a>
The unique ID of the translation.
Type: String
Length Constraints: Fixed length of 38.
Pattern: `\S+`
Required: No

 ** SourceQueryExecutionId **   <a name="athena-Type-CompatibilityContext-SourceQueryExecutionId"></a>
The ID of the original query execution that was translated.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `\S+`
Required: No

 ** SourceWorkGroup **   <a name="athena-Type-CompatibilityContext-SourceWorkGroup"></a>
The name of the workgroup that ran the original query.
Type: String
Pattern: `[a-zA-Z0-9._-]{1,128}`
Required: No

## See Also
<a name="API_CompatibilityContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/athena-2017-05-18/CompatibilityContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/athena-2017-05-18/CompatibilityContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/athena-2017-05-18/CompatibilityContext)
