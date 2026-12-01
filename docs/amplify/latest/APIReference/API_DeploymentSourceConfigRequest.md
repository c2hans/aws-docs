---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DeploymentSourceConfigRequest.html
---

# DeploymentSourceConfigRequest

The source configuration to use for a deployment.

## Contents
<a name="API_DeploymentSourceConfigRequest_Contents"></a>

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** GitSource **   <a name="amplifygen3-Type-DeploymentSourceConfigRequest-GitSource"></a>
The Git source information.
Type: [DeploymentGitSourceRequest](API_DeploymentGitSourceRequest.md) object
Required: No

 ** ManualUploadSource **   <a name="amplifygen3-Type-DeploymentSourceConfigRequest-ManualUploadSource"></a>
The manually uploaded source information.
Type: [DeploymentManualUploadSourceRequest](API_DeploymentManualUploadSourceRequest.md) object
Required: No

## See Also
<a name="API_DeploymentSourceConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DeploymentSourceConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DeploymentSourceConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DeploymentSourceConfigRequest)
