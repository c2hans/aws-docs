---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AppUpdateSourceConfigRequest.html
---

# AppUpdateSourceConfigRequest

The source repository configuration to update for an Amplify Gen 3 app.

## Contents
<a name="API_AppUpdateSourceConfigRequest_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** GitHubSource **   <a name="amplifygen3-Type-AppUpdateSourceConfigRequest-GitHubSource"></a>
The GitHub source repository settings.
Type: [AppUpdateGitHubSourceRequest](API_AppUpdateGitHubSourceRequest.md) object
Required: No

 ** GitLabSource **   <a name="amplifygen3-Type-AppUpdateSourceConfigRequest-GitLabSource"></a>
The GitLab source repository settings.
Type: [AppUpdateGitLabSourceRequest](API_AppUpdateGitLabSourceRequest.md) object
Required: No

 ** NoSource **   <a name="amplifygen3-Type-AppUpdateSourceConfigRequest-NoSource"></a>
Removes the configured source repository.
Type: [NoSource](API_NoSource.md) object
Required: No

## See Also
<a name="API_AppUpdateSourceConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AppUpdateSourceConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AppUpdateSourceConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AppUpdateSourceConfigRequest)
