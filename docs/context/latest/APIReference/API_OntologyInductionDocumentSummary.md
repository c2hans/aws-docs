---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_OntologyInductionDocumentSummary.html
---

# OntologyInductionDocumentSummary

An uploaded document as recorded.

## Contents
<a name="API_OntologyInductionDocumentSummary_Contents"></a>

 ** name **   <a name="context-Type-OntologyInductionDocumentSummary-name"></a>
The document's name, as uploaded.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `(?!\.\.?$)[^/\\\p{Cc}\p{Cs}]+`
Required: Yes

 ** contentType **   <a name="context-Type-OntologyInductionDocumentSummary-contentType"></a>
The document's content type, as declared in the StartOntologyInduction request. Absent only for an induction started before StartOntologyInduction required a content type.
Type: String
Valid Values: `PDF | TXT | MARKDOWN | CSV | JSON | YAML | DOC | DOCX | HTML`
Required: No

 ** sizeBytes **   <a name="context-Type-OntologyInductionDocumentSummary-sizeBytes"></a>
The document's size in bytes.
Type: Long
Required: No

## See Also
<a name="API_OntologyInductionDocumentSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/OntologyInductionDocumentSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/OntologyInductionDocumentSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/OntologyInductionDocumentSummary)
