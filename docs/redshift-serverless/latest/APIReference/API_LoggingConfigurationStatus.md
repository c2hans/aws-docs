---
source_url: https://docs.aws.amazon.com/redshift-serverless/latest/APIReference/API_LoggingConfigurationStatus.html
---

# LoggingConfigurationStatus

The current logging configuration of Amazon Redshift Serverless with express configuration.

## Contents
<a name="API_LoggingConfigurationStatus_Contents"></a>

 ** logExports **   <a name="redshiftserverless-Type-LoggingConfigurationStatus-logExports"></a>
The types of logs exported to Amazon CloudWatch for Amazon Redshift Serverless with express configuration. An empty list means no logs are exported.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 16 items.
Valid Values: `useractivitylog | userlog | connectionlog`
Required: No

 ** s3TablePublishStatus **   <a name="redshiftserverless-Type-LoggingConfigurationStatus-s3TablePublishStatus"></a>
The current status of publishing system tables to Amazon S3 Tables. This field is present only when publishing to S3 Tables is configured. An `UpdateExpressConfiguration` response includes it only when the request enables publishing to S3 Tables. To read the status after any other update, call `GetExpressConfiguration`.
Type: [ExpressS3TablePublishStatus](API_ExpressS3TablePublishStatus.md) object
Required: No

## See Also
<a name="API_LoggingConfigurationStatus_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-serverless-2021-04-21/LoggingConfigurationStatus)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-serverless-2021-04-21/LoggingConfigurationStatus)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-serverless-2021-04-21/LoggingConfigurationStatus)
