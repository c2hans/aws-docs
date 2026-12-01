---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_EntityResolutionConfig.html
---

# EntityResolutionConfig

Specifies whether AWS Context resolves duplicate entities in an agent context after ingestion (offline entity resolution), which produces merge suggestions in the curation queue. Also controls grounding the resource's AWS Glue Data Catalog tables in its ontologies. Merged member-wise on Update.

## Contents
<a name="API_EntityResolutionConfig_Contents"></a>

 ** status **   <a name="context-Type-EntityResolutionConfig-status"></a>
Specifies whether entity resolution and AWS Glue Data Catalog grounding run. A resource that has never set it reads ENABLED. DISABLED stops new runs. A run already started finishes its current step, and a grounding pass that spans several steps stops at the next one.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: No

## See Also
<a name="API_EntityResolutionConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/EntityResolutionConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/EntityResolutionConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/EntityResolutionConfig)
