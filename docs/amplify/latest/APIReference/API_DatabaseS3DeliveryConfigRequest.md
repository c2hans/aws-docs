---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DatabaseS3DeliveryConfigRequest.html
---

# DatabaseS3DeliveryConfigRequest

The Amazon S3 delivery settings to apply to database logs. Amplify delivers the logs to an S3 bucket in your account.

## Contents
<a name="API_DatabaseS3DeliveryConfigRequest_Contents"></a>

 ** Status **   <a name="amplifygen3-Type-DatabaseS3DeliveryConfigRequest-Status"></a>
Specifies whether to deliver database logs to Amazon S3.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** BucketArn **   <a name="amplifygen3-Type-DatabaseS3DeliveryConfigRequest-BucketArn"></a>
The Amazon Resource Name (ARN) of the S3 bucket to deliver the database logs to. Required when Status is ENABLED, unless a bucket is already stored. If you omit this, the stored bucket is used. If you specify a different bucket, delivery moves to that bucket.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:(aws|aws-cn|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*`
Required: No

 ** SamplingRate **   <a name="amplifygen3-Type-DatabaseS3DeliveryConfigRequest-SamplingRate"></a>
The percentage of database log lines to deliver to Amazon S3. When Status is ENABLED, specify a value from 1 to 100. When Status is DISABLED, omit this or specify 0. If you omit this, the stored rate is used, or 100 if no rate is stored.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

## See Also
<a name="API_DatabaseS3DeliveryConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DatabaseS3DeliveryConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DatabaseS3DeliveryConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DatabaseS3DeliveryConfigRequest)
