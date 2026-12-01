---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_DataSourceReference.html
---

# DataSourceReference

Typed reference to the external data source a connection binds to: its `type` and its `location`.

## Contents
<a name="API_DataSourceReference_Contents"></a>

 ** location **   <a name="context-Type-DataSourceReference-location"></a>
Where the data source lives. For this scope, an AWS ARN only.
Type: [DataSourceLocation](API_DataSourceLocation.md) object
Required: Yes

 ** type **   <a name="context-Type-DataSourceReference-type"></a>
The kind of data source.
Valid values:
+  `GLUE_DATA_CATALOG` - An AWS Glue Data Catalog, or an AWS Glue connection that fronts a federated AWS data source.
+  `BEDROCK_KNOWLEDGE_BASE` - An Amazon Bedrock knowledge base.
+  `DATABRICKS` - A Databricks third-party catalog.
+  `SNOWFLAKE` - A Snowflake third-party catalog.
Type: String
Valid Values: `GLUE_DATA_CATALOG | BEDROCK_KNOWLEDGE_BASE | DATABRICKS | SNOWFLAKE`
Required: Yes

## See Also
<a name="API_DataSourceReference_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/DataSourceReference)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/DataSourceReference)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/DataSourceReference)
