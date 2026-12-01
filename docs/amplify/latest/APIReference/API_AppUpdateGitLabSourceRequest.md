---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AppUpdateGitLabSourceRequest.html
---

# AppUpdateGitLabSourceRequest

The GitLab source repository settings to update for an Amplify Gen 3 app.

## Contents
<a name="API_AppUpdateGitLabSourceRequest_Contents"></a>

 ** Owner **   <a name="amplifygen3-Type-AppUpdateGitLabSourceRequest-Owner"></a>
The owner of the repository in the Git provider.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9._-]+`
Required: Yes

 ** RepositoryUrl **   <a name="amplifygen3-Type-AppUpdateGitLabSourceRequest-RepositoryUrl"></a>
The URL of the source repository.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

## See Also
<a name="API_AppUpdateGitLabSourceRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AppUpdateGitLabSourceRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AppUpdateGitLabSourceRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AppUpdateGitLabSourceRequest)
