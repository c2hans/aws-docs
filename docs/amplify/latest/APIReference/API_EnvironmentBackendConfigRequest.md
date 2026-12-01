---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_EnvironmentBackendConfigRequest.html
---

# EnvironmentBackendConfigRequest

The backend settings to apply to an environment when you create it. You can specify these only when the app has a backend.

## Contents
<a name="API_EnvironmentBackendConfigRequest_Contents"></a>

 ** Auth **   <a name="amplifygen3-Type-EnvironmentBackendConfigRequest-Auth"></a>
The authentication settings for the environment's backend, as a JSON document. A secret value must be a reference to a BACKEND-scoped environment variable, in the form ${env:NAME}. If you omit this, the default settings are used.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 32768.
Required: No

 ** Database **   <a name="amplifygen3-Type-EnvironmentBackendConfigRequest-Database"></a>
The database settings for the environment. If you omit this, the plan's defaults are used. A value above the limit of the account's plan causes the next deployment to fail, not this request, because the plan can change between the two.
Type: [DatabaseConfigRequest](API_DatabaseConfigRequest.md) object
Required: No

## See Also
<a name="API_EnvironmentBackendConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/EnvironmentBackendConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/EnvironmentBackendConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/EnvironmentBackendConfigRequest)
