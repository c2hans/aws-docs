---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_BatchGetCommentError.html
---

# BatchGetCommentError

A requested comment that the operation could not return, along with the reason.

## Contents
<a name="API_BatchGetCommentError_Contents"></a>

 ** code **   <a name="assurance-Type-BatchGetCommentError-code"></a>
The error code. Known values: NOT\_FOUND, ACCESS\_DENIED, THROTTLED, INTERNAL\_ERROR.
Type: String
Required: Yes

 ** key **   <a name="assurance-Type-BatchGetCommentError-key"></a>
The identifier of the comment that the operation could not retrieve.
Type: [CommentKey](API_CommentKey.md) object
Required: Yes

 ** message **   <a name="assurance-Type-BatchGetCommentError-message"></a>
A human-readable explanation of why the operation could not return this comment. Intended for display and logging; match on `code` for programmatic handling.
Type: String
Required: Yes

## See Also
<a name="API_BatchGetCommentError_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/BatchGetCommentError)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/BatchGetCommentError)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/BatchGetCommentError)
