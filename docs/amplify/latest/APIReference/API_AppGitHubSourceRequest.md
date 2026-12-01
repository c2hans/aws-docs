---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AppGitHubSourceRequest.html
---

# AppGitHubSourceRequest

The GitHub source repository settings to apply to an Amplify Gen 3 app.

## Contents
<a name="API_AppGitHubSourceRequest_Contents"></a>

 ** ProductionBranch **   <a name="amplifygen3-Type-AppGitHubSourceRequest-ProductionBranch"></a>
The name of the production branch. CreateApp uses this only to set the branch patterns of the Production and Preview environments that it creates. The app doesn't store it. To change the branches that an environment tracks, use UpdateEnvironment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** RepositoryUrl **   <a name="amplifygen3-Type-AppGitHubSourceRequest-RepositoryUrl"></a>
The URL of the source repository.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Required: Yes

## See Also
<a name="API_AppGitHubSourceRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AppGitHubSourceRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AppGitHubSourceRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AppGitHubSourceRequest)
