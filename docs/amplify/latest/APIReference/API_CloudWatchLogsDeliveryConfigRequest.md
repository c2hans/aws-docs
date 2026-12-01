---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_CloudWatchLogsDeliveryConfigRequest.html
---

# CloudWatchLogsDeliveryConfigRequest

The Amazon CloudWatch Logs delivery settings to apply for access logs.

## Contents
<a name="API_CloudWatchLogsDeliveryConfigRequest_Contents"></a>

 ** Status **   <a name="amplifygen3-Type-CloudWatchLogsDeliveryConfigRequest-Status"></a>
Specifies whether access logs are delivered to CloudWatch Logs.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** SamplingRate **   <a name="amplifygen3-Type-CloudWatchLogsDeliveryConfigRequest-SamplingRate"></a>
The percentage of requests to log.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

## See Also
<a name="API_CloudWatchLogsDeliveryConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/CloudWatchLogsDeliveryConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/CloudWatchLogsDeliveryConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/CloudWatchLogsDeliveryConfigRequest)
