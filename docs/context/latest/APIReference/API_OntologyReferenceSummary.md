---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_OntologyReferenceSummary.html
---

# OntologyReferenceSummary

An ontology that an `IMPORT_ONTOLOGY` task was started with, and the version that was requested.

## Contents
<a name="API_OntologyReferenceSummary_Contents"></a>

 ** ontologyArn **   <a name="context-Type-OntologyReferenceSummary-ontologyArn"></a>
The Amazon Resource Name (ARN) of the ontology to import.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:(\d{12})?:ontology/[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** ontologyVersion **   <a name="context-Type-OntologyReferenceSummary-ontologyVersion"></a>
The ontology version, as requested. Absent if the request omitted it, in which case the task imported the default version at the time the import ran.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)`
Required: No

## See Also
<a name="API_OntologyReferenceSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/OntologyReferenceSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/OntologyReferenceSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/OntologyReferenceSummary)
