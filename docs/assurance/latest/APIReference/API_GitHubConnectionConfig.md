---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_GitHubConnectionConfig.html
---

# GitHubConnectionConfig

The GitHub account to connect.

## Contents
<a name="API_GitHubConnectionConfig_Contents"></a>

 ** account **   <a name="assurance-Type-GitHubConnectionConfig-account"></a>
The name of the GitHub organization or user account to connect. You can omit it for the first connection to an account. Specify it if another environment already installed the AWS Assurance app on the account.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 39.
Pattern: `[a-zA-Z0-9-]+`
Required: No

## See Also
<a name="API_GitHubConnectionConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/GitHubConnectionConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/GitHubConnectionConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/GitHubConnectionConfig)
