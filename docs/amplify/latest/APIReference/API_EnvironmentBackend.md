---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_EnvironmentBackend.html
---

# EnvironmentBackend

The backend settings for an environment.

## Contents
<a name="API_EnvironmentBackend_Contents"></a>

 ** Auth **   <a name="amplifygen3-Type-EnvironmentBackend-Auth"></a>
The authentication settings for the environment's backend, as a JSON document, from the most recent successful CreateEnvironment or UpdateEnvironment request. The settings take effect at the next deployment.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 32768.
Required: No

 ** Database **   <a name="amplifygen3-Type-EnvironmentBackend-Database"></a>
The database settings for the environment, from the most recent successful CreateEnvironment or UpdateEnvironment request. The settings take effect at the next deployment.
Type: [DatabaseConfig](API_DatabaseConfig.md) object
Required: No

 ** DatabaseLogConfig **   <a name="amplifygen3-Type-EnvironmentBackend-DatabaseLogConfig"></a>
The delivery settings for the environment's database logs.
Type: [DatabaseLogConfig](API_DatabaseLogConfig.md) object
Required: No

## See Also
<a name="API_EnvironmentBackend_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/EnvironmentBackend)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/EnvironmentBackend)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/EnvironmentBackend)
