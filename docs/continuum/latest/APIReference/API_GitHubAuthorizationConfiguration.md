---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_GitHubAuthorizationConfiguration.html
---

# GitHubAuthorizationConfiguration

Write-only OAuth credentials used to authorize a GitHub.com integration. Not stored or returned after creation.

## Contents
<a name="API_GitHubAuthorizationConfiguration_Contents"></a>

 ** authorizationCode **   <a name="continuum-Type-GitHubAuthorizationConfiguration-authorizationCode"></a>
OAuth authorization code returned by GitHub after the user authorizes the application.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

 ** state **   <a name="continuum-Type-GitHubAuthorizationConfiguration-state"></a>
Opaque `state` echoed back by GitHub in its OAuth callback. Must match the state that StartIntegrationAuthorization returned to the same AWS account; the authorization request must have sent that call's codeChallenge. The state can be redeemed once.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** redirectUrl **   <a name="continuum-Type-GitHubAuthorizationConfiguration-redirectUrl"></a>
Optional redirect URL used to obtain the authorization code. Must match one of the redirect URLs registered on the GitHub App. If omitted, the App's default redirect URL is used. Not stored or returned.
Type: String
Length Constraints: Minimum length of 9. Maximum length of 2083.
Pattern: `https://(.*)`
Required: No

## See Also
<a name="API_GitHubAuthorizationConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/GitHubAuthorizationConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/GitHubAuthorizationConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/GitHubAuthorizationConfiguration)
