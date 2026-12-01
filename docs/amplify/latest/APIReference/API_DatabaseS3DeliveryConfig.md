---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DatabaseS3DeliveryConfig.html
---

# DatabaseS3DeliveryConfig

The Amazon S3 delivery settings for database logs. Amplify delivers the logs to an S3 bucket in your account.

## Contents
<a name="API_DatabaseS3DeliveryConfig_Contents"></a>

 ** Status **   <a name="amplifygen3-Type-DatabaseS3DeliveryConfig-Status"></a>
Specifies whether database logs are delivered to Amazon S3.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** BucketArn **   <a name="amplifygen3-Type-DatabaseS3DeliveryConfig-BucketArn"></a>
The Amazon Resource Name (ARN) of the S3 bucket that receives the database logs. The bucket is kept while delivery is DISABLED.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:(aws|aws-cn|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*`
Required: No

 ** SamplingRate **   <a name="amplifygen3-Type-DatabaseS3DeliveryConfig-SamplingRate"></a>
The percentage of database log lines that are delivered to Amazon S3, from 0 to 100. Absent when no rate is stored, in which case 100% of the lines are delivered.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

## See Also
<a name="API_DatabaseS3DeliveryConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DatabaseS3DeliveryConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DatabaseS3DeliveryConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DatabaseS3DeliveryConfig)
