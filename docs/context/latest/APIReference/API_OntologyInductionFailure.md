---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_OntologyInductionFailure.html
---

# OntologyInductionFailure

Details of why an ontology induction is `FAILED`. Use `code` to decide how to respond. `message` is a human-readable description that you shouldn't parse. Both members are always present together.

## Contents
<a name="API_OntologyInductionFailure_Contents"></a>

 ** code **   <a name="context-Type-OntologyInductionFailure-code"></a>
A code that identifies why the induction failed. Codes include the following:
+  `INPUT_UNREADABLE` - AWS Context couldn't read an uploaded document.
+  `TOO_MANY_DOCUMENTS` - The request has more documents than one induction accepts.
+  `SEED_INVALID` - The seed ontology's source document was deleted, is larger than 400,000 bytes, or doesn't parse.
+  `FRAGMENT_EMPTY` - The induction found nothing to induce in the documents, and there is no seed to start from.
+  `FRAGMENT_FAILED` - Inducing from a document failed after retries.
+  `DOCUMENT_FILTERED` - The model that drafts the ontology refused to process a document.
+  `MERGE_FAILED` - Merging the results from the documents failed after retries.
+  `INDUCED_TOO_LARGE` - The draft is larger than the maximum size of an ontology.
+  `DRAFT_WRITE_FAILED` - AWS Context couldn't save the draft.
+  `TIMED_OUT` - The induction didn't finish within its time limit.
+  `RUN_STOPPED` - The run stopped before it finished.
If AWS Context rejects the induced draft, `code` is the code that CreateOntology reports for the same problem (see `OntologyIssueCode`), for example `RDF_PARSE_ERROR` or `NO_CLASSES`.
For `INPUT_UNREADABLE`, `TOO_MANY_DOCUMENTS`, `SEED_INVALID`, `FRAGMENT_EMPTY`, `DOCUMENT_FILTERED`, and `INDUCED_TOO_LARGE`, fix the input, and then start a new induction. For the other codes, start a new induction with the same input. New codes can be added, so handle a code that you don't recognize. Use `code`, not `message`, to decide how to respond.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[A-Z][A-Z0-9_]*`
Required: Yes

 ** message **   <a name="context-Type-OntologyInductionFailure-message"></a>
A human-readable description of why the induction failed. Use `code`, not `message`, to decide how to respond.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

## See Also
<a name="API_OntologyInductionFailure_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/OntologyInductionFailure)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/OntologyInductionFailure)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/OntologyInductionFailure)
