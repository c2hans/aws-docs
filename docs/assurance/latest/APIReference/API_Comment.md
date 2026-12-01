---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_Comment.html
---

# Comment

Full comment structure returned in responses.

## Contents
<a name="API_Comment_Contents"></a>

 ** commentId **   <a name="assurance-Type-Comment-commentId"></a>
The unique identifier of the comment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** content **   <a name="assurance-Type-Comment-content"></a>
The free-text content of the comment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: Yes

 ** controlId **   <a name="assurance-Type-Comment-controlId"></a>
The control identifier. Optional. If omitted, the operation applies to the full framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: Yes

 ** environment **   <a name="assurance-Type-Comment-environment"></a>
The name of the governance environment the comment belongs to.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 36.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9\-]*`
Required: Yes

 ** framework **   <a name="assurance-Type-Comment-framework"></a>
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: Yes

 ** frameworkVersion **   <a name="assurance-Type-Comment-frameworkVersion"></a>
The version of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

 ** project **   <a name="assurance-Type-Comment-project"></a>
The name of the project.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

 ** addedBy **   <a name="assurance-Type-Comment-addedBy"></a>
The identity of the principal who added the comment.
Type: String
Required: No

 ** createdAt **   <a name="assurance-Type-Comment-createdAt"></a>
The timestamp when the comment was created.
Type: Timestamp
Required: No

 ** taskId **   <a name="assurance-Type-Comment-taskId"></a>
The identifier of the task.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: No

 ** updatedAt **   <a name="assurance-Type-Comment-updatedAt"></a>
The timestamp when the comment was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_Comment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/Comment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/Comment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/Comment)
