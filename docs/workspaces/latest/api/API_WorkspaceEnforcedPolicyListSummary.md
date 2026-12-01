---
source_url: https://docs.aws.amazon.com/workspaces/latest/api/API_WorkspaceEnforcedPolicyListSummary.html
---

# WorkspaceEnforcedPolicyListSummary

Summary information about a WorkSpace-enforced policy in a list.

## Contents
<a name="API_WorkspaceEnforcedPolicyListSummary_Contents"></a>

 ** Id **   <a name="WorkSpaces-Type-WorkspaceEnforcedPolicyListSummary-Id"></a>
The identifier of the WorkSpace-enforced policy.
Type: String
Length Constraints: Minimum length of 13. Maximum length of 64.
Pattern: `^wsep-[0-9a-z]{8,59}$`
Required: Yes

 ** Name **   <a name="WorkSpaces-Type-WorkspaceEnforcedPolicyListSummary-Name"></a>
The name of the WorkSpace-enforced policy.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** Owner **   <a name="WorkSpaces-Type-WorkspaceEnforcedPolicyListSummary-Owner"></a>
The owner of the WorkSpace-enforced policy:
+  `SELF` – Your account owns the policy.
+  `AMAZON` – Amazon owns the policy. You can use it, but you can't change or delete it.
Type: String
Valid Values: `SELF | AMAZON`
Required: Yes

## See Also
<a name="API_WorkspaceEnforcedPolicyListSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/workspaces-2015-04-08/WorkspaceEnforcedPolicyListSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/workspaces-2015-04-08/WorkspaceEnforcedPolicyListSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/workspaces-2015-04-08/WorkspaceEnforcedPolicyListSummary)
