---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_AppBuildConfigRequest.html
---

# AppBuildConfigRequest

The build settings to apply to an Amplify Gen 3 app.

## Contents
<a name="API_AppBuildConfigRequest_Contents"></a>

 ** BuildCommand **   <a name="amplifygen3-Type-AppBuildConfigRequest-BuildCommand"></a>
The command that builds the application.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** InstallCommand **   <a name="amplifygen3-Type-AppBuildConfigRequest-InstallCommand"></a>
The command that installs dependencies during the build.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** OutputDirectory **   <a name="amplifygen3-Type-AppBuildConfigRequest-OutputDirectory"></a>
The directory that contains the build output to deploy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** RootDirectory **   <a name="amplifygen3-Type-AppBuildConfigRequest-RootDirectory"></a>
The directory in the repository that contains the application source.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

## See Also
<a name="API_AppBuildConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/AppBuildConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/AppBuildConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/AppBuildConfigRequest)
