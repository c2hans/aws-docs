---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_PermissionSetDetail.html
---

# PermissionSetDetail

Full detail of a permission set.

## Contents
<a name="API_PermissionSetDetail_Contents"></a>

 ** createdAt **   <a name="assurance-Type-PermissionSetDetail-createdAt"></a>
The timestamp when the permission set was created.
Type: Timestamp
Required: Yes

 ** name **   <a name="assurance-Type-PermissionSetDetail-name"></a>
The name of the permission set.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9 ._-]+`
Required: Yes

 ** permissions **   <a name="assurance-Type-PermissionSetDetail-permissions"></a>
The permissions granted by the permission set.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-_:/.]*`
Required: Yes

 ** permissionSetId **   <a name="assurance-Type-PermissionSetDetail-permissionSetId"></a>
The identifier of the permission set.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-_:/.]*`
Required: Yes

 ** description **   <a name="assurance-Type-PermissionSetDetail-description"></a>
A description of the permission set.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u001F\u007F-\u009F#<>"'\\]*`
Required: No

 ** updatedAt **   <a name="assurance-Type-PermissionSetDetail-updatedAt"></a>
The timestamp when the permission set was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_PermissionSetDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/PermissionSetDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/PermissionSetDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/PermissionSetDetail)
