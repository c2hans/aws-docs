---
source_url: https://docs.aws.amazon.com/context/latest/APIReference/API_AuthorizationRequired.html
---

# AuthorizationRequired

The end user must open `authorizationUrl` and consent to third-party access before you retry the request.

## Contents
<a name="API_AuthorizationRequired_Contents"></a>

 ** authorizationUrl **   <a name="context-Type-AuthorizationRequired-authorizationUrl"></a>
The URL the end user opens to consent. Single-use and bound to the caller's identity.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 4096.
Required: Yes

 ** message **   <a name="context-Type-AuthorizationRequired-message"></a>
A short, user-facing explanation of what is being authorized.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

## See Also
<a name="API_AuthorizationRequired_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/context-2022-07-26/AuthorizationRequired)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/context-2022-07-26/AuthorizationRequired)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/context-2022-07-26/AuthorizationRequired)
