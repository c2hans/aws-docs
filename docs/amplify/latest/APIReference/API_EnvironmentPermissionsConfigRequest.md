---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_EnvironmentPermissionsConfigRequest.html
---

# EnvironmentPermissionsConfigRequest

The IAM role settings for an environment.

## Contents
<a name="API_EnvironmentPermissionsConfigRequest_Contents"></a>

 ** ExecutionRoleArn **   <a name="amplifygen3-Type-EnvironmentPermissionsConfigRequest-ExecutionRoleArn"></a>
The Amazon Resource Name (ARN) of the IAM role for the environment.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Required: Yes

 ** PermissionMode **   <a name="amplifygen3-Type-EnvironmentPermissionsConfigRequest-PermissionMode"></a>
The permission mode for the environment's IAM role. The default is SCOPED.
Type: String
Valid Values: `SCOPED | FULL`
Required: No

## See Also
<a name="API_EnvironmentPermissionsConfigRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/EnvironmentPermissionsConfigRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/EnvironmentPermissionsConfigRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/EnvironmentPermissionsConfigRequest)
