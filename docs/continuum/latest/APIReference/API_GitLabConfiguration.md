---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_GitLabConfiguration.html
---

# GitLabConfiguration

Configuration for a GitLab integration using a pasted access token.

## Contents
<a name="API_GitLabConfiguration_Contents"></a>

 ** accessToken **   <a name="continuum-Type-GitLabConfiguration-accessToken"></a>
GitLab access token. Write-only; not stored or returned after creation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

 ** instanceUrl **   <a name="continuum-Type-GitLabConfiguration-instanceUrl"></a>
HTTPS base URL of the GitLab instance (gitlab.com or self-managed).
Type: String
Length Constraints: Minimum length of 9. Maximum length of 2083.
Pattern: `https://\S+`
Required: Yes

 ** targetPath **   <a name="continuum-Type-GitLabConfiguration-targetPath"></a>
Group or project path the integration targets.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[A-Za-z0-9][A-Za-z0-9._\-]*(/[A-Za-z0-9][A-Za-z0-9._\-]*)*`
Required: Yes

 ** targetType **   <a name="continuum-Type-GitLabConfiguration-targetType"></a>
Whether the integration targets a group or a single project.
Type: String
Valid Values: `GROUP | PROJECT`
Required: Yes

## See Also
<a name="API_GitLabConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/GitLabConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/GitLabConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/GitLabConfiguration)
