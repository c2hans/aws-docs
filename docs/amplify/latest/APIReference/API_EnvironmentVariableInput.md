---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_EnvironmentVariableInput.html
---

# EnvironmentVariableInput

An environment variable to set.

## Contents
<a name="API_EnvironmentVariableInput_Contents"></a>

 ** Key **   <a name="amplifygen3-Type-EnvironmentVariableInput-Key"></a>
The key of the environment variable.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z]([a-zA-Z0-9_])*`
Required: Yes

 ** Type **   <a name="amplifygen3-Type-EnvironmentVariableInput-Type"></a>
The type of the environment variable. Valid values:
+ PLAINTEXT: The value is returned when you read the variable.
+ SENSITIVE: The value is omitted when you read the variable.
Type: String
Valid Values: `PLAINTEXT | SENSITIVE`
Required: Yes

 ** Value **   <a name="amplifygen3-Type-EnvironmentVariableInput-Value"></a>
The value of the environment variable.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: Yes

 ** Comment **   <a name="amplifygen3-Type-EnvironmentVariableInput-Comment"></a>
An optional comment describing the environment variable.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** Scope **   <a name="amplifygen3-Type-EnvironmentVariableInput-Scope"></a>
The scope where the environment variable is available. Valid values:
+ ALL: The variable is available to the build and the runtime.
+ BACKEND: The variable is available only to the app's backend, not to the build or the runtime.
The default is ALL.
Type: String
Valid Values: `BUILD | RUNTIME | ALL | BACKEND`
Required: No

## See Also
<a name="API_EnvironmentVariableInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/EnvironmentVariableInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/EnvironmentVariableInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/EnvironmentVariableInput)
