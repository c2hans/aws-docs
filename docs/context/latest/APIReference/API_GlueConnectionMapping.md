---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_GlueConnectionMapping.html
---

# GlueConnectionMapping

A GlueConnectionMapping binds one resource in the connection's `scope` to an existing AWS Glue connection that you specify for it. The mapping covers every scope selector that names that resource. For a `redshiftNamespace`, AWS Context does not check which resource your AWS Glue connection targets. AWS Context does not revalidate an update that resends the stored list unchanged. A response does not return a status for each mapping.

## Contents
<a name="API_GlueConnectionMapping_Contents"></a>

 ** glueConnectionArn **   <a name="context-Type-GlueConnectionMapping-glueConnectionArn"></a>
The ARN of your AWS Glue connection for `path`, in your account and Region. Required. The connection type must be one that `path` accepts:
+  `redshiftNamespace` - A `REDSHIFT` unified connection (ConnectionSchemaVersion 2).
+  `rdsInstance` and `rdsDatabase` - A `POSTGRESQL` unified connection, or, for an RDS DB instance, also `ORACLE`, with its `DATABASE` property set to that `rdsDatabase`.
+  `snowflakeDatabase` - A `SNOWFLAKE` connection with a `ROLE_ARN` and its `DATABASE` property set to that database. The `ROLE_ARN` must allow `glue:GetConnection` on that connection.
AWS Context synchronizes the database through this connection. It doesn't change `DATABASE` on a connection that it didn't create. If AWS Glue is still validating the connection, the request fails with `ConflictException`. If its validation failed, the request fails with `AccessDeniedException`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:(aws|aws-cn|aws-us-gov):.*`
Required: Yes

 ** path **   <a name="context-Type-GlueConnectionMapping-path"></a>
The resource that this mapping binds, root first, in the same form as `scope.selectors[].path`. Required. Contains 1–2 segments:
+ On a `GLUE_DATA_CATALOG` connection, either a `redshiftNamespace` segment whose ID is an Amazon Redshift namespace ARN (`namespace:<id>`, or `namespace/<id>` for Amazon Redshift Serverless), or an `rdsInstance` segment whose ID is an Amazon RDS DB cluster or DB instance ARN (`cluster:<id>` or `db:<id>`) followed by an `rdsDatabase` segment whose ID is the database name. The ARN must be in your account and Region.
+ On a `SNOWFLAKE` connection whose `dataSource` is an AWS Glue connection, a `snowflakeDatabase` segment whose ID is the database name, at most 255 characters.
Type: Array of [PathSegment](API_PathSegment.md) objects
Array Members: Minimum number of 1 item. Maximum number of 2 items.
Required: Yes

## See Also
<a name="API_GlueConnectionMapping_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/GlueConnectionMapping)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/GlueConnectionMapping)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/GlueConnectionMapping)
