---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DatabaseCloudWatchLogsDeliveryConfigRequest.html
---

# DatabaseCloudWatchLogsDeliveryConfigRequest

The Amazon CloudWatch Logs delivery settings to apply to database logs. Amplify delivers the logs to a log group that it creates in your account, named /aws/amplifygen3/app-name/environment-name/database-logs.

## Contents
<a name="API_DatabaseCloudWatchLogsDeliveryConfigRequest_Contents"></a>

 ** Status **   <a name="amplifygen3-Type-DatabaseCloudWatchLogsDeliveryConfigRequest-Status"></a>
Specifies whether to deliver database logs to CloudWatch Logs.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** SamplingRate **   <a name="amplifygen3-Type-DatabaseCloudWatchLogsDeliveryConfigRequest-SamplingRate"></a>
The percentage of database log lines to deliver to CloudWatch Logs. When Status is ENABLED, specify a value from 1 to 100. When Status is DISABLED, omit this or specify 0. If you omit this, the stored rate is used, or 100 if no rate is stored.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

## See Also
<a name="API_DatabaseCloudWatchLogsDeliveryConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DatabaseCloudWatchLogsDeliveryConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DatabaseCloudWatchLogsDeliveryConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DatabaseCloudWatchLogsDeliveryConfigRequest)
