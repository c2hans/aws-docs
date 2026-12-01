---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_WafS3DeliveryConfigRequest.html
---

# WafS3DeliveryConfigRequest

The Amazon S3 delivery settings to apply for AWS WAF logs.

## Contents
<a name="API_WafS3DeliveryConfigRequest_Contents"></a>

 ** Status **   <a name="amplifygen3-Type-WafS3DeliveryConfigRequest-Status"></a>
Specifies whether AWS WAF logs are delivered to Amazon S3.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** BucketArn **   <a name="amplifygen3-Type-WafS3DeliveryConfigRequest-BucketArn"></a>
The Amazon Resource Name (ARN) of the Amazon S3 bucket. If you specify a different bucket while S3 delivery is enabled, delivery moves to that bucket. Logs written during the move may be lost.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:(aws|aws-cn|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*`
Required: No

 ** SamplingRate **   <a name="amplifygen3-Type-WafS3DeliveryConfigRequest-SamplingRate"></a>
The percentage of requests to log.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

 ** Scope **   <a name="amplifygen3-Type-WafS3DeliveryConfigRequest-Scope"></a>
The requests to log. Valid values:
+ ALL\_REQUESTS: Logs every request that AWS WAF evaluates.
+ BLOCKED\_ONLY: Logs only the requests that AWS WAF blocks.
Type: String
Valid Values: `ALL_REQUESTS | BLOCKED_ONLY`
Required: No

## See Also
<a name="API_WafS3DeliveryConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/WafS3DeliveryConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/WafS3DeliveryConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/WafS3DeliveryConfigRequest)
