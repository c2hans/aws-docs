---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DeploymentManualUploadSourceRequest.html
---

# DeploymentManualUploadSourceRequest

The manually uploaded source information to use for a deployment.

## Contents
<a name="API_DeploymentManualUploadSourceRequest_Contents"></a>

 ** SourceType **   <a name="amplifygen3-Type-DeploymentManualUploadSourceRequest-SourceType"></a>
The type of source. Valid values:
+ SOURCE\_CODE: Your application source code, which Amplify Gen 3 builds.
+ PREBUILT\_ARTIFACT: A prebuilt artifact, which Amplify Gen 3 uploads as is. Amplify Gen 3 still optimizes the artifact for performance when you deploy your app.
Type: String
Valid Values: `SOURCE_CODE | PREBUILT_ARTIFACT`
Required: Yes

 ** SourceUploadId **   <a name="amplifygen3-Type-DeploymentManualUploadSourceRequest-SourceUploadId"></a>
The ID of the source upload.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9-]+`
Required: Yes

## See Also
<a name="API_DeploymentManualUploadSourceRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DeploymentManualUploadSourceRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DeploymentManualUploadSourceRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DeploymentManualUploadSourceRequest)
