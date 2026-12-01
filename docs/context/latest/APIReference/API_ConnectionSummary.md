---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_ConnectionSummary.html
---

# ConnectionSummary

A summary of a connection, as returned by ListConnections. It includes `name`, so you can find connections by name without calling GetConnection for each one.

## Contents
<a name="API_ConnectionSummary_Contents"></a>

 ** id **   <a name="context-Type-ConnectionSummary-id"></a>
The ID of the connection.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]+(-[a-z0-9]+)*`
Required: Yes

 ** arn **   <a name="context-Type-ConnectionSummary-arn"></a>
The ARN of the connection.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 180.
Pattern: `arn:(aws|aws-cn|aws-us-gov):context:[a-z0-9\-]{1,32}:\d{12}:connection/[a-z0-9]+(-[a-z0-9]+)*`
Required: No

 ** createdAt **   <a name="context-Type-ConnectionSummary-createdAt"></a>
The date and time when the connection was created.
Type: Timestamp
Required: No

 ** dataSource **   <a name="context-Type-ConnectionSummary-dataSource"></a>
The connection's data source: its type and location ARN, in the same form as the `dataSource` that GetConnection returns.
Type: [DataSourceReference](API_DataSourceReference.md) object
Required: No

 ** name **   <a name="context-Type-ConnectionSummary-name"></a>
The name of the connection.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 63.
Pattern: `[a-zA-Z][a-zA-Z0-9-]*`
Required: No

 ** scope **   <a name="context-Type-ConnectionSummary-scope"></a>
The part of the data source that the connection ingests, in the same form as the `scope` that GetConnection returns. Absent or empty if the connection ingests the whole source.
Type: [DataSourceScope](API_DataSourceScope.md) object
Required: No

 ** status **   <a name="context-Type-ConnectionSummary-status"></a>
The status of the connection.
Valid values:
+  `CREATING` - Validation or provisioning is in progress.
+  `ACTIVE` - The data source is reachable and, for a third-party connection, AWS Glue has provisioned catalog synchronization. This does not mean a crawl has started or completed.
+  `UPDATING` - The connection is being updated.
+  `DELETING` - The connection is being deleted.
+  `FAILED` - Validation or provisioning failed terminally.
Type: String
Valid Values: `CREATING | ACTIVE | UPDATING | DELETING | FAILED`
Required: No

 ** type **   <a name="context-Type-ConnectionSummary-type"></a>
The kind of external data source.
Valid values:
+  `GLUE_DATA_CATALOG` - An AWS Glue Data Catalog, or an AWS Glue connection that fronts a federated AWS data source.
+  `BEDROCK_KNOWLEDGE_BASE` - An Amazon Bedrock knowledge base.
+  `DATABRICKS` - A Databricks third-party catalog.
+  `SNOWFLAKE` - A Snowflake third-party catalog.
Type: String
Valid Values: `GLUE_DATA_CATALOG | BEDROCK_KNOWLEDGE_BASE | DATABRICKS | SNOWFLAKE`
Required: No

 ** updatedAt **   <a name="context-Type-ConnectionSummary-updatedAt"></a>
The date and time when the connection was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_ConnectionSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/ConnectionSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/ConnectionSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/ConnectionSummary)
