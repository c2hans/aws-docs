---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_EnvironmentUpdateBackendRequest.html
---

# EnvironmentUpdateBackendRequest

The backend settings to update for an environment. If you omit a member, that setting is unchanged.

## Contents
<a name="API_EnvironmentUpdateBackendRequest_Contents"></a>

 ** Auth **   <a name="amplifygen3-Type-EnvironmentUpdateBackendRequest-Auth"></a>
The authentication settings for the environment's backend, as a JSON document. If you omit this, the stored settings are unchanged. Specify an empty JSON object ({}) to reset the settings to the defaults.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 32768.
Required: No

 ** Database **   <a name="amplifygen3-Type-EnvironmentUpdateBackendRequest-Database"></a>
The database settings for the environment. If you omit this, the stored settings are unchanged. If you specify this, it replaces the stored settings, so a member that you omit uses the plan's default. A value above the limit of the account's plan causes the next deployment to fail, not this request, because the plan can change between the two.
Type: [DatabaseConfigRequest](API_DatabaseConfigRequest.md) object
Required: No

 ** DatabaseLogConfig **   <a name="amplifygen3-Type-EnvironmentUpdateBackendRequest-DatabaseLogConfig"></a>
The delivery settings for the environment's database logs. If you omit this, the stored settings are unchanged. You can specify this only when the app has a backend, unless the request only turns off delivery destinations.
Type: [DatabaseLogConfigRequest](API_DatabaseLogConfigRequest.md) object
Required: No

## See Also
<a name="API_EnvironmentUpdateBackendRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/EnvironmentUpdateBackendRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/EnvironmentUpdateBackendRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/EnvironmentUpdateBackendRequest)
