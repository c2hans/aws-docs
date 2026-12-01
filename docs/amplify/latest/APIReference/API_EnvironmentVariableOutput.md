---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_EnvironmentVariableOutput.html
---

# EnvironmentVariableOutput

An environment variable for an environment.

## Contents
<a name="API_EnvironmentVariableOutput_Contents"></a>

 ** Key **   <a name="amplifygen3-Type-EnvironmentVariableOutput-Key"></a>
The key of the environment variable.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z]([a-zA-Z0-9_])*`
Required: Yes

 ** Type **   <a name="amplifygen3-Type-EnvironmentVariableOutput-Type"></a>
The type of the environment variable.
Type: String
Valid Values: `PLAINTEXT | SENSITIVE`
Required: Yes

 ** Comment **   <a name="amplifygen3-Type-EnvironmentVariableOutput-Comment"></a>
An optional comment describing the environment variable.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** Scope **   <a name="amplifygen3-Type-EnvironmentVariableOutput-Scope"></a>
The scope where the environment variable is available.
Type: String
Valid Values: `BUILD | RUNTIME | ALL | BACKEND`
Required: No

 ** SourceIntegrationArn **   <a name="amplifygen3-Type-EnvironmentVariableOutput-SourceIntegrationArn"></a>
The Amazon Resource Name (ARN) of the integration that provides this environment variable, if any.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws[a-zA-Z-]*:amplifygen3:[a-z0-9-]+:[0-9]{12}:integration-configuration/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?`
Required: No

 ** Value **   <a name="amplifygen3-Type-EnvironmentVariableOutput-Value"></a>
The value of the environment variable. Omitted for secrets.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: No

## See Also
<a name="API_EnvironmentVariableOutput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/EnvironmentVariableOutput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/EnvironmentVariableOutput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/EnvironmentVariableOutput)
