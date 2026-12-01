---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_TaskInputConfigurationSummary.html
---

# TaskInputConfigurationSummary

The task's input as StartTask received it, except that document content is never returned.

## Contents
<a name="API_TaskInputConfigurationSummary_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** importDataDictionary **   <a name="context-Type-TaskInputConfigurationSummary-importDataDictionary"></a>
The data dictionary documents that an `IMPORT_DATA_DICTIONARY` task was started with.
Type: [ImportDataDictionaryTaskSummary](API_ImportDataDictionaryTaskSummary.md) object
Required: No

 ** importOntology **   <a name="context-Type-TaskInputConfigurationSummary-importOntology"></a>
The ontologies that an `IMPORT_ONTOLOGY` task was started with.
Type: [ImportOntologyTaskSummary](API_ImportOntologyTaskSummary.md) object
Required: No

 ** importVerifiedQueries **   <a name="context-Type-TaskInputConfigurationSummary-importVerifiedQueries"></a>
The verified query documents that an `IMPORT_VERIFIED_QUERIES` task was started with.
Type: [ImportVerifiedQueriesTaskSummary](API_ImportVerifiedQueriesTaskSummary.md) object
Required: No

## See Also
<a name="API_TaskInputConfigurationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/TaskInputConfigurationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/TaskInputConfigurationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/TaskInputConfigurationSummary)
