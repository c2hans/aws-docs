---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_CommentKey.html
---

# CommentKey

Identifying key for a single comment in a batch request (within the environment and project named in the request).

## Contents
<a name="API_CommentKey_Contents"></a>

 ** commentId **   <a name="assurance-Type-CommentKey-commentId"></a>
The unique identifier of the comment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: Yes

 ** controlId **   <a name="assurance-Type-CommentKey-controlId"></a>
The control identifier. Optional. If omitted, the operation applies to the full framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._()-]*`
Required: Yes

 ** framework **   <a name="assurance-Type-CommentKey-framework"></a>
The name of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._:-]*`
Required: Yes

 ** frameworkVersion **   <a name="assurance-Type-CommentKey-frameworkVersion"></a>
The version of the compliance framework.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-zA-Z0-9][a-zA-Z0-9._-]*`
Required: Yes

## See Also
<a name="API_CommentKey_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/CommentKey)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/CommentKey)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/CommentKey)
