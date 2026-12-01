---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DatabaseCloudWatchLogsDeliveryConfig.html
---

# DatabaseCloudWatchLogsDeliveryConfig

The Amazon CloudWatch Logs delivery settings for database logs. Amplify delivers the logs to a log group that it creates in your account, named /aws/amplifygen3/app-name/environment-name/database-logs.

## Contents
<a name="API_DatabaseCloudWatchLogsDeliveryConfig_Contents"></a>

 ** Status **   <a name="amplifygen3-Type-DatabaseCloudWatchLogsDeliveryConfig-Status"></a>
Specifies whether database logs are delivered to CloudWatch Logs.
Type: String
Valid Values: `ENABLED | DISABLED`
Required: Yes

 ** LogGroupArn **   <a name="amplifygen3-Type-DatabaseCloudWatchLogsDeliveryConfig-LogGroupArn"></a>
The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group that receives the database logs. Present while delivery is ENABLED.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws:logs:[a-z0-9-]+:[0-9]{12}:log-group:.+`
Required: No

 ** SamplingRate **   <a name="amplifygen3-Type-DatabaseCloudWatchLogsDeliveryConfig-SamplingRate"></a>
The percentage of database log lines that are delivered to CloudWatch Logs, from 0 to 100. Absent when no rate is stored, in which case 100% of the lines are delivered.
Type: Integer
Valid Range: Minimum value of 0. Maximum value of 100.
Required: No

## See Also
<a name="API_DatabaseCloudWatchLogsDeliveryConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DatabaseCloudWatchLogsDeliveryConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DatabaseCloudWatchLogsDeliveryConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DatabaseCloudWatchLogsDeliveryConfig)
