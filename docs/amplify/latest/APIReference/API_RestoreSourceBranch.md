---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_RestoreSourceBranch.html
---

# RestoreSourceBranch

The branch that a restored branch was restored from, and the point in time it was restored to.

## Contents
<a name="API_RestoreSourceBranch_Contents"></a>

 ** BranchArn **   <a name="amplifygen3-Type-RestoreSourceBranch-BranchArn"></a>
The Amazon Resource Name (ARN) of the branch that the data was restored from.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `arn:(aws|aws-cn|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: Yes

 ** BranchName **   <a name="amplifygen3-Type-RestoreSourceBranch-BranchName"></a>
The name of the branch that the data was restored from.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-z0-9]([a-z0-9-]*[a-z0-9])?`
Required: Yes

 ** RestoreToTime **   <a name="amplifygen3-Type-RestoreSourceBranch-RestoreToTime"></a>
The point in time that the data was restored to.
Type: Timestamp
Required: Yes

## See Also
<a name="API_RestoreSourceBranch_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/RestoreSourceBranch)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/RestoreSourceBranch)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/RestoreSourceBranch)
