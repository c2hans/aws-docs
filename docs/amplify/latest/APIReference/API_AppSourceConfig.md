---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AppSourceConfig.html
---

# AppSourceConfig

The source repository configuration for an Amplify Gen 3 app.

## Contents
<a name="API_AppSourceConfig_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** GitHubSource **   <a name="amplifygen3-Type-AppSourceConfig-GitHubSource"></a>
The GitHub source repository settings.
Type: [AppGitHubSource](API_AppGitHubSource.md) object
Required: No

 ** GitLabSource **   <a name="amplifygen3-Type-AppSourceConfig-GitLabSource"></a>
The GitLab source repository settings.
Type: [AppGitLabSource](API_AppGitLabSource.md) object
Required: No

## See Also
<a name="API_AppSourceConfig_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AppSourceConfig)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AppSourceConfig)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AppSourceConfig)
