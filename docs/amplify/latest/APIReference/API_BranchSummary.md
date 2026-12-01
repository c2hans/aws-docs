---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_BranchSummary.html
---

# BranchSummary

Summary information about a branch.

## Contents
<a name="API_BranchSummary_Contents"></a>

 ** BranchArn **   <a name="amplifygen3-Type-BranchSummary-BranchArn"></a>
The Amazon Resource Name (ARN) of the branch.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: Yes

 ** BranchName **   <a name="amplifygen3-Type-BranchSummary-BranchName"></a>
The name of the branch.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: Yes

 ** CreatedAt **   <a name="amplifygen3-Type-BranchSummary-CreatedAt"></a>
The time at which the branch was created. The value is in ISO-8601 format.
Type: Timestamp
Required: Yes

 ** GitBranchName **   <a name="amplifygen3-Type-BranchSummary-GitBranchName"></a>
The name of the Git branch that the branch was created for. Present only for a branch that was created for a Git branch.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** SourceBranch **   <a name="amplifygen3-Type-BranchSummary-SourceBranch"></a>
The branch that this branch was restored from. Present only for a branch that was created by RestoreBranch.
Type: [RestoreSourceBranch](API_RestoreSourceBranch.md) object
Required: No

## See Also
<a name="API_BranchSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/BranchSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/BranchSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/BranchSummary)
