---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_OntologyInductionDocument.html
---

# OntologyInductionDocument

One input document, uploaded in the request. The documents are the material that the ontology is induced from, not an ontology, so they don't use OntologySourceFormat. Only the seed and the induced result are Turtle.

## Contents
<a name="API_OntologyInductionDocument_Contents"></a>

 ** content **   <a name="context-Type-OntologyInductionDocument-content"></a>
The content of the document, of the type that `contentType` specifies. Each document can be up to 10,485,760 bytes (10 MiB), and all the documents in the request together up to 10 MiB.
Type: Base64-encoded binary data object
Length Constraints: Minimum length of 1. Maximum length of 10485760.
Required: Yes

 ** contentType **   <a name="context-Type-OntologyInductionDocument-contentType"></a>
The document's type. Its bytes must be a real document of this type. Otherwise the request fails with ValidationException.
Type: String
Valid Values: `PDF | TXT | MARKDOWN | CSV | JSON | YAML | DOC | DOCX | HTML`
Required: Yes

 ** name **   <a name="context-Type-OntologyInductionDocument-name"></a>
The name of the document. Each document in the request needs its own name, and the name only labels the document, whose type `contentType` sets.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Pattern: `(?!\.\.?$)[^/\\\p{Cc}\p{Cs}]+`
Required: Yes

## See Also
<a name="API_OntologyInductionDocument_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/OntologyInductionDocument)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/OntologyInductionDocument)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/OntologyInductionDocument)
