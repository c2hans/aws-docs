---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_OntologyInductionInputConfig.html
---

# OntologyInductionInputConfig

The input to induce an ontology from. Set exactly one member. Currently, the only member is `documents`, the documents that you upload in the request.

## Contents
<a name="API_OntologyInductionInputConfig_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** documents **   <a name="context-Type-OntologyInductionInputConfig-documents"></a>
Documents uploaded in the request.
Type: Array of [OntologyInductionDocument](API_OntologyInductionDocument.md) objects
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Required: No

## See Also
<a name="API_OntologyInductionInputConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/OntologyInductionInputConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/OntologyInductionInputConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/OntologyInductionInputConfig)
