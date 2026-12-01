---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_GithubOAuthConfigurationInput.html
---

# GithubOAuthConfigurationInput

Settings for a provider that obtains credentials from GitHub. GitHub's OAuth endpoints are known to the service, so only client credentials are required.

## Contents
<a name="API_GithubOAuthConfigurationInput_Contents"></a>

 ** clientAuthenticationConfiguration **   <a name="credentialbrokercontrol-Type-GithubOAuthConfigurationInput-clientAuthenticationConfiguration"></a>
The OAuth client credentials a provider uses to authenticate to its authorization server. Supply this when creating a provider; on update, omit it to leave the existing client unchanged. Any client secret given here is write-only and is never returned on reads.
Type: [ClientAuthenticationConfigurationInput](API_ClientAuthenticationConfigurationInput.md) object
Required: No

## See Also
<a name="API_GithubOAuthConfigurationInput_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/GithubOAuthConfigurationInput)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/GithubOAuthConfigurationInput)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/GithubOAuthConfigurationInput)
