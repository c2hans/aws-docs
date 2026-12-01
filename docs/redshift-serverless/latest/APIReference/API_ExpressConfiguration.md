---
source_url: https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_ExpressConfiguration.html
---

# ExpressConfiguration

The configuration of Amazon Redshift Serverless with express configuration.

## Contents
<a name="API_ExpressConfiguration_Contents"></a>

 ** configParameters **   <a name="redshiftserverless-Type-ExpressConfiguration-configParameters"></a>
An array of parameters that are set for Amazon Redshift Serverless with express configuration. The response includes default values for parameters that you haven't set. Query monitoring rule parameters such as `max_join_row_count` are not returned when they are not set or are set to `-1`. The exception is `max_query_execution_time`, which defaults to `14400`.
Type: Array of [ConfigParameter](API_ConfigParameter.md) objects
Required: No

 ** dbName **   <a name="redshiftserverless-Type-ExpressConfiguration-dbName"></a>
The name of the database. The value is always `dev`.
Type: String
Required: No

 ** endpoint **   <a name="redshiftserverless-Type-ExpressConfiguration-endpoint"></a>
The service-managed regional endpoint that you run queries against, in the form `express-default.express.region.redshift-serverless.amazonaws.com`. The port is always `5439`.
Type: [Endpoint](API_Endpoint.md) object
Required: No

 ** loggingConfiguration **   <a name="redshiftserverless-Type-ExpressConfiguration-loggingConfiguration"></a>
The logging configuration of Amazon Redshift Serverless with express configuration: the audit logs exported to Amazon CloudWatch and the status of publishing system tables to Amazon S3 Tables.
Type: [LoggingConfigurationStatus](API_LoggingConfigurationStatus.md) object
Required: No

 ** maxCapacity **   <a name="redshiftserverless-Type-ExpressConfiguration-maxCapacity"></a>
The maximum capacity that Amazon Redshift Serverless with express configuration uses to serve queries, in Redshift Processing Units (RPUs). The response omits this field when no maximum capacity is set. In that case, capacity scales up to 512 RPUs.
Type: Integer
Required: No

 ** workgroupArn **   <a name="redshiftserverless-Type-ExpressConfiguration-workgroupArn"></a>
The Amazon Resource Name (ARN) of the default endpoint, in the form `arn:aws-partition:redshift-serverless:region:account-id:workgroup/express/express-default`.
Type: String
Required: No

 ** workgroupName **   <a name="redshiftserverless-Type-ExpressConfiguration-workgroupName"></a>
The name of the default endpoint. The value is always `express-default`.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 63.
Pattern: `[a-z0-9-]+`
Required: No

## See Also
<a name="API_ExpressConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-serverless-2021-04-21/ExpressConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-serverless-2021-04-21/ExpressConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-serverless-2021-04-21/ExpressConfiguration)
