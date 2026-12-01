---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DeploymentBackend.html
---

# DeploymentBackend

The backend settings that a deployment captured when it was created.

## Contents
<a name="API_DeploymentBackend_Contents"></a>

 ** Auth **   <a name="amplifygen3-Type-DeploymentBackend-Auth"></a>
The authentication settings that the deployment sent to its branch, as a JSON document, whether or not the deployment succeeded.
Type: String
Length Constraints: Minimum length of 2. Maximum length of 32768.
Required: No

 ** Database **   <a name="amplifygen3-Type-DeploymentBackend-Database"></a>
The database settings that the deployment sent to its branch, whether or not the deployment succeeded.
Type: [DatabaseConfig](API_DatabaseConfig.md) object
Required: No

 ** MigrationsDirectory **   <a name="amplifygen3-Type-DeploymentBackend-MigrationsDirectory"></a>
The directory that contains the migration files, relative to the root of the source.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

## See Also
<a name="API_DeploymentBackend_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DeploymentBackend)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DeploymentBackend)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DeploymentBackend)
