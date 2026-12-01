---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_EnvironmentSummary.html
---

# EnvironmentSummary

Summary information for an environment.

## Contents
<a name="API_EnvironmentSummary_Contents"></a>

 ** AppName **   <a name="amplifygen3-Type-EnvironmentSummary-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** CreatedAt **   <a name="amplifygen3-Type-EnvironmentSummary-CreatedAt"></a>
The time at which the environment was created. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

 ** EnvironmentArn **   <a name="amplifygen3-Type-EnvironmentSummary-EnvironmentArn"></a>
The Amazon Resource Name (ARN) of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

 ** EnvironmentName **   <a name="amplifygen3-Type-EnvironmentSummary-EnvironmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** Type **   <a name="amplifygen3-Type-EnvironmentSummary-Type"></a>
The type of the environment.
Type: String
Valid Values: `PRODUCTION | PREVIEW | CUSTOM`
Required: Yes

 ** Backend **   <a name="amplifygen3-Type-EnvironmentSummary-Backend"></a>
The backend log settings for the environment. Present only when the app has a backend.
Type: [EnvironmentBackendSummary](API_EnvironmentBackendSummary.md) object
Required: No

 ** SourceConfig **   <a name="amplifygen3-Type-EnvironmentSummary-SourceConfig"></a>
The source configuration for the environment.
Type: [EnvironmentSourceConfig](API_EnvironmentSourceConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** UpdatedAt **   <a name="amplifygen3-Type-EnvironmentSummary-UpdatedAt"></a>
The time at which the environment was last updated. The value is in ISO-8601 format.
Type: Timestamp
Required: No

 ** WafLogConfigs **   <a name="amplifygen3-Type-EnvironmentSummary-WafLogConfigs"></a>
A list of the environment's AWS WAF log configurations. Omitted when the environment has no WAF log configuration.
Type: Array of [WafLogConfig](API_WafLogConfig.md) objects
Array Members: Fixed number of 1 item.
Required: No

 ** Web **   <a name="amplifygen3-Type-EnvironmentSummary-Web"></a>
The web hosting settings for the environment.
Type: [EnvironmentWebConfigSummary](API_EnvironmentWebConfigSummary.md) object
Required: No

## See Also
<a name="API_EnvironmentSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/EnvironmentSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/EnvironmentSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/EnvironmentSummary)
