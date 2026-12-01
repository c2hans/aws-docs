---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_OntologyMapping.html
---

# OntologyMapping

A single ontology mapping entry within a ConnectionMapping. Contains the ontology identifier.

## Contents
<a name="API_OntologyMapping_Contents"></a>

 ** ontologyId **   <a name="context-Type-OntologyMapping-ontologyId"></a>
The ontology that this mapping targets, by its ID or ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `(arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:(\d{12})?:ontology/)?[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

## See Also
<a name="API_OntologyMapping_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/OntologyMapping)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/OntologyMapping)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/OntologyMapping)
