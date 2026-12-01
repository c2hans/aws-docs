---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_TaskInputConfiguration.html
---

# TaskInputConfiguration

What a task does and what it reads: exactly one member, which sets the task's type.

## Contents
<a name="API_TaskInputConfiguration_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** importDataDictionary **   <a name="context-Type-TaskInputConfiguration-importDataDictionary"></a>
Imports a data dictionary into the agent context from documents of type `CSV`, `JSON`, `YAML`, or `MARKDOWN`. The task's type is `IMPORT_DATA_DICTIONARY`.
Type: [ImportDataDictionaryTaskConfiguration](API_ImportDataDictionaryTaskConfiguration.md) object
Required: No

 ** importOntology **   <a name="context-Type-TaskInputConfiguration-importOntology"></a>
Imports one or more ontologies into the agent context. The task's type is `IMPORT_ONTOLOGY`.
Type: [ImportOntologyTaskConfiguration](API_ImportOntologyTaskConfiguration.md) object
Required: No

 ** importVerifiedQueries **   <a name="context-Type-TaskInputConfiguration-importVerifiedQueries"></a>
Imports verified queries into the agent context from documents of type `SQL`, `CSV`, `JSON`, or `TXT`. The task's type is `IMPORT_VERIFIED_QUERIES`.
Type: [ImportVerifiedQueriesTaskConfiguration](API_ImportVerifiedQueriesTaskConfiguration.md) object
Required: No

## See Also
<a name="API_TaskInputConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/TaskInputConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/TaskInputConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/TaskInputConfiguration)
