---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_WorkspaceEnforcedPolicyError.html
---

# WorkspaceEnforcedPolicyError

Describes a WorkSpace-enforced policy that the service couldn't return.

## Contents
<a name="API_WorkspaceEnforcedPolicyError_Contents"></a>

 ** ErrorCode **   <a name="WorkSpaces-Type-WorkspaceEnforcedPolicyError-ErrorCode"></a>
The reason that the service couldn't return the item. `NOT_FOUND` indicates that the item doesn't exist or isn't available to your account.
Type: String
Valid Values: `NOT_FOUND`
Required: Yes

 ** Message **   <a name="WorkSpaces-Type-WorkspaceEnforcedPolicyError-Message"></a>
A description of the error.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: Yes

 ** PolicyId **   <a name="WorkSpaces-Type-WorkspaceEnforcedPolicyError-PolicyId"></a>
The identifier of the policy.
Type: String
Length Constraints: Minimum length of 13. Maximum length of 64.
Pattern: `^wsep-[0-9a-z]{8,59}$`
Required: Yes

## See Also
<a name="API_WorkspaceEnforcedPolicyError_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/WorkspaceEnforcedPolicyError)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/WorkspaceEnforcedPolicyError)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/WorkspaceEnforcedPolicyError)
