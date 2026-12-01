---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AppSourceConfigRequest.html
---

# AppSourceConfigRequest

The source repository configuration to apply to an Amplify Gen 3 app.

## Contents
<a name="API_AppSourceConfigRequest_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** GitHubSource **   <a name="amplifygen3-Type-AppSourceConfigRequest-GitHubSource"></a>
The GitHub source repository settings.
Type: [AppGitHubSourceRequest](API_AppGitHubSourceRequest.md) object
Required: No

 ** GitLabSource **   <a name="amplifygen3-Type-AppSourceConfigRequest-GitLabSource"></a>
The GitLab source repository settings.
Type: [AppGitLabSourceRequest](API_AppGitLabSourceRequest.md) object
Required: No

## See Also
<a name="API_AppSourceConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AppSourceConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AppSourceConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AppSourceConfigRequest)
