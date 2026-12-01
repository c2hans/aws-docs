---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DatabaseLogConfigRequest.html
---

# DatabaseLogConfigRequest

The delivery settings to apply to an environment's database logs. If you omit a destination, its stored settings are unchanged. For an environment of an app with a backend, delivery to CloudWatch Logs is enabled at 100% by default, and delivery to Amazon S3 isn't set.

## Contents
<a name="API_DatabaseLogConfigRequest_Contents"></a>

 ** CloudWatchLogsConfig **   <a name="amplifygen3-Type-DatabaseLogConfigRequest-CloudWatchLogsConfig"></a>
The Amazon CloudWatch Logs delivery settings.
Type: [DatabaseCloudWatchLogsDeliveryConfigRequest](API_DatabaseCloudWatchLogsDeliveryConfigRequest.md) object
Required: No

 ** S3Config **   <a name="amplifygen3-Type-DatabaseLogConfigRequest-S3Config"></a>
The Amazon S3 delivery settings.
Type: [DatabaseS3DeliveryConfigRequest](API_DatabaseS3DeliveryConfigRequest.md) object
Required: No

## See Also
<a name="API_DatabaseLogConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DatabaseLogConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DatabaseLogConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DatabaseLogConfigRequest)
