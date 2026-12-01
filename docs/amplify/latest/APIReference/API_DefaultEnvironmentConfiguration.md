---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DefaultEnvironmentConfiguration.html
---

# DefaultEnvironmentConfiguration

The settings for one of the environments that Amplify creates with an app.

## Contents
<a name="API_DefaultEnvironmentConfiguration_Contents"></a>

 ** EnvironmentPermissionsConfig **   <a name="amplifygen3-Type-DefaultEnvironmentConfiguration-EnvironmentPermissionsConfig"></a>
The IAM role settings for the environment.
Type: [EnvironmentPermissionsConfigRequest](API_EnvironmentPermissionsConfigRequest.md) object
Required: Yes

 ** EnvironmentType **   <a name="amplifygen3-Type-DefaultEnvironmentConfiguration-EnvironmentType"></a>
The type of the environment that these settings apply to.
Type: String
Valid Values: `PRODUCTION | PREVIEW`
Required: Yes

 ** Backend **   <a name="amplifygen3-Type-DefaultEnvironmentConfiguration-Backend"></a>
The backend settings for the environment. You can specify this only when the app has a backend.
Type: [EnvironmentBackendConfigRequest](API_EnvironmentBackendConfigRequest.md) object
Required: No

 ** EnvironmentNetworkConfig **   <a name="amplifygen3-Type-DefaultEnvironmentConfiguration-EnvironmentNetworkConfig"></a>
The VPC network configuration for the environment's build and server-side rendering compute.
Type: [EnvironmentNetworkConfigRequest](API_EnvironmentNetworkConfigRequest.md) object
Required: No

## See Also
<a name="API_DefaultEnvironmentConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DefaultEnvironmentConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DefaultEnvironmentConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DefaultEnvironmentConfiguration)
