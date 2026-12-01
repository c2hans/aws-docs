---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_DeploymentSummary.html
---

# DeploymentSummary

Summary information for a deployment.

## Contents
<a name="API_DeploymentSummary_Contents"></a>

 ** CreatedAt **   <a name="amplifygen3-Type-DeploymentSummary-CreatedAt"></a>
The time at which the deployment was created. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

 ** DeploymentArn **   <a name="amplifygen3-Type-DeploymentSummary-DeploymentArn"></a>
The Amazon Resource Name (ARN) of the deployment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Required: Yes

 ** DeploymentId **   <a name="amplifygen3-Type-DeploymentSummary-DeploymentId"></a>
The ID of the deployment.
Type: String
Length Constraints: Fixed length of 10.
Pattern: `[a-z0-9]{10}`
Required: Yes

 ** EnvironmentName **   <a name="amplifygen3-Type-DeploymentSummary-EnvironmentName"></a>
The name of the environment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** Status **   <a name="amplifygen3-Type-DeploymentSummary-Status"></a>
The status of the deployment.
Type: String
Valid Values: `QUEUED | IN_PROGRESS | SUCCEEDED | FAILED | EXPIRED | CANCELLED`
Required: Yes

 ** AppName **   <a name="amplifygen3-Type-DeploymentSummary-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: No

 ** BranchArn **   <a name="amplifygen3-Type-DeploymentSummary-BranchArn"></a>
The Amazon Resource Name (ARN) of the branch that the deployment ran against.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: No

 ** BranchName **   <a name="amplifygen3-Type-DeploymentSummary-BranchName"></a>
The name of the branch that the deployment ran against.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: No

 ** Description **   <a name="amplifygen3-Type-DeploymentSummary-Description"></a>
The description of the deployment.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** DomainName **   <a name="amplifygen3-Type-DeploymentSummary-DomainName"></a>
The fully qualified domain name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** EndedAt **   <a name="amplifygen3-Type-DeploymentSummary-EndedAt"></a>
The time at which processing ended. The value is in ISO-8601 format.
Type: Timestamp
Required: No

 ** ExpiredAt **   <a name="amplifygen3-Type-DeploymentSummary-ExpiredAt"></a>
The time at which the deployment expired. The value is in ISO-8601 format.
Type: Timestamp
Required: No

 ** SourceConfig **   <a name="amplifygen3-Type-DeploymentSummary-SourceConfig"></a>
The source configuration for the deployment.
Type: [DeploymentSourceConfig](API_DeploymentSourceConfig.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

 ** StartedAt **   <a name="amplifygen3-Type-DeploymentSummary-StartedAt"></a>
The time at which processing started. The value is in ISO-8601 format.
Type: Timestamp
Required: No

 ** StatusReason **   <a name="amplifygen3-Type-DeploymentSummary-StatusReason"></a>
The reason for the status.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1000.
Required: No

 ** StatusReasonCode **   <a name="amplifygen3-Type-DeploymentSummary-StatusReasonCode"></a>
A code that identifies the reason for the status.
Type: String
Valid Values: `INTERNAL_SERVICE_ERROR | BUILD_FAILED | BUILD_TIMEOUT | OUTPUT_DIRECTORY_NOT_FOUND | GIT_CLONE_FAILED | SOURCE_DOWNLOAD_FAILED | CONFIG_RETRIEVAL_FAILED | BINDING_RESOLUTION_FAILED | RESOURCE_DELETED | COLLAPSED | AT_ACCOUNT_CONCURRENCY_LIMIT | OTHER_DEPLOYMENT_IN_PROGRESS | MIGRATION_FAILED | BRANCH_LIMIT_EXCEEDED | PUBLISHABLE_KEY_LIMIT_EXCEEDED | ROLE_NOT_ASSUMABLE`
Required: No

## See Also
<a name="API_DeploymentSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/DeploymentSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/DeploymentSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/DeploymentSummary)
