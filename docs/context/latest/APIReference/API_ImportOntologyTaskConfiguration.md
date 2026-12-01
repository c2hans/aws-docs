---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_ImportOntologyTaskConfiguration.html
---

# ImportOntologyTaskConfiguration

The input of a task that imports ontologies into the agent context: 1 to 10 ontologies, imported in the order given.

## Contents
<a name="API_ImportOntologyTaskConfiguration_Contents"></a>

 ** ontologies **   <a name="context-Type-ImportOntologyTaskConfiguration-ontologies"></a>
The ontologies to import, in import order. Each ARN can appear only once.
Type: Array of [OntologyReference](API_OntologyReference.md) objects
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Required: Yes

## See Also
<a name="API_ImportOntologyTaskConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/ImportOntologyTaskConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/ImportOntologyTaskConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/ImportOntologyTaskConfiguration)
