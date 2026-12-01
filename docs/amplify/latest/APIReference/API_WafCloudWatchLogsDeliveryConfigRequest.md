---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_WafCloudWatchLogsDeliveryConfigRequest.html
---

# WafCloudWatchLogsDeliveryConfigRequest

The Amazon CloudWatch Logs delivery settings to apply for AWS WAF logs.

## Contents
<a name="API_WafCloudWatchLogsDeliveryConfigRequest_Contents"></a>

 ** Status **   <a name="amplifygen3-Type-WafCloudWatchLogsDeliveryConfigRequest-Status"></a>
Specifies whether AWS WAF logs are delivered to CloudWatch Logs.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** SamplingRate **   <a name="amplifygen3-Type-WafCloudWatchLogsDeliveryConfigRequest-SamplingRate"></a>
The percentage of requests to log.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

 ** Scope **   <a name="amplifygen3-Type-WafCloudWatchLogsDeliveryConfigRequest-Scope"></a>
The requests to log. Valid values:
+ ALL\_REQUESTS: Logs every request that AWS WAF evaluates.
+ BLOCKED\_ONLY: Logs only the requests that AWS WAF blocks.
Type: String
Valid Values: `ALL_REQUESTS | BLOCKED_ONLY`
Required: No

## See Also
<a name="API_WafCloudWatchLogsDeliveryConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/WafCloudWatchLogsDeliveryConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/WafCloudWatchLogsDeliveryConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/WafCloudWatchLogsDeliveryConfigRequest)
