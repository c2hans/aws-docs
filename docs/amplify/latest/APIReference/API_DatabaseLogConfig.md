---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DatabaseLogConfig.html
---

# DatabaseLogConfig

The delivery settings for an environment's database logs. Database logs contain the error, warning, and migration messages from the databases of every branch of the environment. Each destination has its own status and sampling rate.

## Contents
<a name="API_DatabaseLogConfig_Contents"></a>

 ** CloudWatchLogsConfig **   <a name="amplifygen3-Type-DatabaseLogConfig-CloudWatchLogsConfig"></a>
The Amazon CloudWatch Logs delivery settings.
Type: [DatabaseCloudWatchLogsDeliveryConfig](API_DatabaseCloudWatchLogsDeliveryConfig.md) object
Required: No

 ** S3Config **   <a name="amplifygen3-Type-DatabaseLogConfig-S3Config"></a>
The Amazon S3 delivery settings.
Type: [DatabaseS3DeliveryConfig](API_DatabaseS3DeliveryConfig.md) object
Required: No

## See Also
<a name="API_DatabaseLogConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DatabaseLogConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DatabaseLogConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DatabaseLogConfig)
