---
source_url: https://docs.aws.amazon.com/cloudwatch-omni/latest/APIReference/API_SloServiceAttributes.html
---

# SloServiceAttributes

The service an SLO is about, as OpenTelemetry resource attributes. Only serviceName is required; set the other members to tell apart services that share a name.

## Contents
<a name="API_SloServiceAttributes_Contents"></a>

 ** serviceName **   <a name="cloudwatchomni-Type-SloServiceAttributes-serviceName"></a>
The name of the service, the OpenTelemetry service.name attribute.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_:/.@-]+`
Required: Yes

 ** cloudAccountId **   <a name="cloudwatchomni-Type-SloServiceAttributes-cloudAccountId"></a>
The cloud account the service runs in, the OpenTelemetry cloud.account.id attribute.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_:/.@-]+`
Required: No

 ** cloudProvider **   <a name="cloudwatchomni-Type-SloServiceAttributes-cloudProvider"></a>
The cloud provider the service runs on, the OpenTelemetry cloud.provider attribute, such as aws.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_:/.@-]+`
Required: No

 ** cloudRegion **   <a name="cloudwatchomni-Type-SloServiceAttributes-cloudRegion"></a>
The cloud region the service runs in, the OpenTelemetry cloud.region attribute, such as us-east-1.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_:/.@-]+`
Required: No

 ** deploymentEnvironmentName **   <a name="cloudwatchomni-Type-SloServiceAttributes-deploymentEnvironmentName"></a>
The deployment environment of the service, the OpenTelemetry deployment.environment.name attribute, such as prod.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_:/.@-]+`
Required: No

 ** serviceNamespace **   <a name="cloudwatchomni-Type-SloServiceAttributes-serviceNamespace"></a>
The namespace of the service, the OpenTelemetry service.namespace attribute.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9_:/.@-]+`
Required: No

## See Also
<a name="API_SloServiceAttributes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/cloudwatchomni-2025-01-01/SloServiceAttributes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/cloudwatchomni-2025-01-01/SloServiceAttributes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/cloudwatchomni-2025-01-01/SloServiceAttributes)
