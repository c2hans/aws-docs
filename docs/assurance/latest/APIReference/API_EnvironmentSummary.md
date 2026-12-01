---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_EnvironmentSummary.html
---

# EnvironmentSummary

Summary of a governance environment, containing only limited information.

## Contents
<a name="API_EnvironmentSummary_Contents"></a>

 ** environmentArn **   <a name="assurance-Type-EnvironmentSummary-environmentArn"></a>
The ARN of this governance environment.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 512.
Pattern: `arn:.+`
Required: Yes

 ** environmentId **   <a name="assurance-Type-EnvironmentSummary-environmentId"></a>
The unique identifier of the environment.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 36.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-]*`
Required: Yes

 ** environmentName **   <a name="assurance-Type-EnvironmentSummary-environmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9._-]+`
Required: Yes

 ** status **   <a name="assurance-Type-EnvironmentSummary-status"></a>
The current lifecycle state of the environment.
Type: String
Valid Values: `CREATED`
Required: Yes

## See Also
<a name="API_EnvironmentSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/EnvironmentSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/EnvironmentSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/EnvironmentSummary)
