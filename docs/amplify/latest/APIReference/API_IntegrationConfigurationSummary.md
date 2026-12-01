---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_IntegrationConfigurationSummary.html
---

# IntegrationConfigurationSummary

Summary information for an integration configuration.

## Contents
<a name="API_IntegrationConfigurationSummary_Contents"></a>

 ** CreatedAt **   <a name="amplifygen3-Type-IntegrationConfigurationSummary-CreatedAt"></a>
The time at which the integration configuration was created. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

 ** EnvironmentVariables **   <a name="amplifygen3-Type-IntegrationConfigurationSummary-EnvironmentVariables"></a>
The environment variables that the integration provides to the environments that it is connected to.
Type: Array of [IntegrationEnvironmentVariable](API_IntegrationEnvironmentVariable.md) objects
Required: Yes

 ** IntegrationArn **   <a name="amplifygen3-Type-IntegrationConfigurationSummary-IntegrationArn"></a>
The Amazon Resource Name (ARN) of the integration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

 ** IntegrationName **   <a name="amplifygen3-Type-IntegrationConfigurationSummary-IntegrationName"></a>
The name of the integration.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 140.
Pattern: `[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`
Required: Yes

 ** IntegrationTypeId **   <a name="amplifygen3-Type-IntegrationConfigurationSummary-IntegrationTypeId"></a>
The ID of the integration type.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** ResourceConfiguration **   <a name="amplifygen3-Type-IntegrationConfigurationSummary-ResourceConfiguration"></a>
The resource configuration for the integration.
Type: [ResourceConfiguration](API_ResourceConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** UpdatedAt **   <a name="amplifygen3-Type-IntegrationConfigurationSummary-UpdatedAt"></a>
The time at which the integration configuration was last updated. The value is in ISO-8601 format.
Type: Timestamp
Required: No

## See Also
<a name="API_IntegrationConfigurationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/IntegrationConfigurationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/IntegrationConfigurationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/IntegrationConfigurationSummary)
