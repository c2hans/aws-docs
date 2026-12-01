---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_IntegrationEnvironmentVariableInput.html
---

# IntegrationEnvironmentVariableInput

An environment variable to set for an integration.

## Contents
<a name="API_IntegrationEnvironmentVariableInput_Contents"></a>

 ** Key **   <a name="amplifygen3-Type-IntegrationEnvironmentVariableInput-Key"></a>
The key of the environment variable.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z]([a-zA-Z0-9_])*`
Required: Yes

 ** KeyOverride **   <a name="amplifygen3-Type-IntegrationEnvironmentVariableInput-KeyOverride"></a>
An alternate key to expose the environment variable under in your environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z]([a-zA-Z0-9_])*`
Required: No

 ** Type **   <a name="amplifygen3-Type-IntegrationEnvironmentVariableInput-Type"></a>
The type of the environment variable.
Type: String
Valid Values: `PLAINTEXT | SENSITIVE`
Required: No

 ** Value **   <a name="amplifygen3-Type-IntegrationEnvironmentVariableInput-Value"></a>
The value of the environment variable.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: No

## See Also
<a name="API_IntegrationEnvironmentVariableInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/IntegrationEnvironmentVariableInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/IntegrationEnvironmentVariableInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/IntegrationEnvironmentVariableInput)
