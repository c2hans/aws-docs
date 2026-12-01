---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_WafCloudWatchLogsDeliveryConfig.html
---

# WafCloudWatchLogsDeliveryConfig

The Amazon CloudWatch Logs delivery settings for AWS WAF logs.

## Contents
<a name="API_WafCloudWatchLogsDeliveryConfig_Contents"></a>

 ** Status **   <a name="amplifygen3-Type-WafCloudWatchLogsDeliveryConfig-Status"></a>
Specifies whether AWS WAF logs are delivered to CloudWatch Logs.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** LogGroupArn **   <a name="amplifygen3-Type-WafCloudWatchLogsDeliveryConfig-LogGroupArn"></a>
The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:(aws|aws-cn|aws-us-gov):logs:[a-z0-9-]+:[0-9]{12}:log-group:.+`
Required: No

 ** SamplingRate **   <a name="amplifygen3-Type-WafCloudWatchLogsDeliveryConfig-SamplingRate"></a>
The percentage of requests to log.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

 ** Scope **   <a name="amplifygen3-Type-WafCloudWatchLogsDeliveryConfig-Scope"></a>
The requests to log. Valid values:
+ ALL\_REQUESTS: Logs every request that AWS WAF evaluates.
+ BLOCKED\_ONLY: Logs only the requests that AWS WAF blocks.
Type: String
Valid Values: `ALL_REQUESTS | BLOCKED_ONLY`
Required: No

## See Also
<a name="API_WafCloudWatchLogsDeliveryConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/WafCloudWatchLogsDeliveryConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/WafCloudWatchLogsDeliveryConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/WafCloudWatchLogsDeliveryConfig)
