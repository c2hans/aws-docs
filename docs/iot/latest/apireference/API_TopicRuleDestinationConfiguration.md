---
source_url: https://docs.aws.amazon.com/iot/latest/apireference/API_TopicRuleDestinationConfiguration.html
---

# TopicRuleDestinationConfiguration

Configuration of the topic rule destination.

## Contents
<a name="API_TopicRuleDestinationConfiguration_Contents"></a>

 ** httpUrlConfiguration **   <a name="iot-Type-TopicRuleDestinationConfiguration-httpUrlConfiguration"></a>
Configuration of the HTTP URL.
Type: [HttpUrlDestinationConfiguration](API_HttpUrlDestinationConfiguration.md) object
Required: No

 ** influxDBConfiguration **   <a name="iot-Type-TopicRuleDestinationConfiguration-influxDBConfiguration"></a>
The configuration of an InfluxDB topic rule destination, which you specify when you call `CreateTopicRuleDestination`.
Type: [InfluxDBDestinationConfiguration](API_InfluxDBDestinationConfiguration.md) object
Required: No

 ** vpcConfiguration **   <a name="iot-Type-TopicRuleDestinationConfiguration-vpcConfiguration"></a>
Configuration of the virtual private cloud (VPC) connection.
Type: [VpcDestinationConfiguration](API_VpcDestinationConfiguration.md) object
Required: No

## See Also
<a name="API_TopicRuleDestinationConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iot-2015-05-28/TopicRuleDestinationConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iot-2015-05-28/TopicRuleDestinationConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iot-2015-05-28/TopicRuleDestinationConfiguration)
