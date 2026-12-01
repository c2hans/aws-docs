---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_PermissionSetSummary.html
---

# PermissionSetSummary

Summary of a permission set for list operations.

## Contents
<a name="API_PermissionSetSummary_Contents"></a>

 ** name **   <a name="assurance-Type-PermissionSetSummary-name"></a>
The name of the permission set.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9 ._-]+`
Required: Yes

 ** permissionCount **   <a name="assurance-Type-PermissionSetSummary-permissionCount"></a>
The number of permissions in the permission set.
Type: Integer
Valid Range: Minimum value of 0.
Required: Yes

 ** permissionSetId **   <a name="assurance-Type-PermissionSetSummary-permissionSetId"></a>
The identifier of the permission set.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-_:/.]*`
Required: Yes

## See Also
<a name="API_PermissionSetSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/PermissionSetSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/PermissionSetSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/PermissionSetSummary)
