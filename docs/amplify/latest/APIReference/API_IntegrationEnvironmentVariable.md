---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_IntegrationEnvironmentVariable.html
---

# IntegrationEnvironmentVariable

An environment variable provided by an integration.

## Contents
<a name="API_IntegrationEnvironmentVariable_Contents"></a>

 ** Key **   <a name="amplifygen3-Type-IntegrationEnvironmentVariable-Key"></a>
The key of the environment variable.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z]([a-zA-Z0-9_])*`
Required: Yes

 ** KeyOverride **   <a name="amplifygen3-Type-IntegrationEnvironmentVariable-KeyOverride"></a>
An alternate key to expose the environment variable under in your environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z]([a-zA-Z0-9_])*`
Required: No

 ** Type **   <a name="amplifygen3-Type-IntegrationEnvironmentVariable-Type"></a>
The type of the environment variable.
Type: String
Valid Values: `PLAINTEXT | SENSITIVE`
Required: No

 ** Value **   <a name="amplifygen3-Type-IntegrationEnvironmentVariable-Value"></a>
The value of the environment variable. Omitted for secrets.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: No

## See Also
<a name="API_IntegrationEnvironmentVariable_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/IntegrationEnvironmentVariable)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/IntegrationEnvironmentVariable)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/IntegrationEnvironmentVariable)
