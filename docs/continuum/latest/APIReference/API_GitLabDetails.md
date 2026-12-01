---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_GitLabDetails.html
---

# GitLabDetails

Details for a GitLab integration.

## Contents
<a name="API_GitLabDetails_Contents"></a>

 ** instanceUrl **   <a name="continuum-Type-GitLabDetails-instanceUrl"></a>
The instance Url.
Type: String
Length Constraints: Minimum length of 9. Maximum length of 2083.
Pattern: `https://\S+`
Required: Yes

 ** targetPath **   <a name="continuum-Type-GitLabDetails-targetPath"></a>
The target Path.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[A-Za-z0-9][A-Za-z0-9._\-]*(/[A-Za-z0-9][A-Za-z0-9._\-]*)*`
Required: Yes

 ** targetType **   <a name="continuum-Type-GitLabDetails-targetType"></a>
The target Type.
Type: String
Valid Values: `GROUP | PROJECT`
Required: Yes

 ** tokenRotation **   <a name="continuum-Type-GitLabDetails-tokenRotation"></a>
The token Rotation.
Type: String
Valid Values: `AUTOMATIC | NONE`
Required: Yes

 ** expiresAt **   <a name="continuum-Type-GitLabDetails-expiresAt"></a>
The expires At.
Type: Timestamp
Required: No

## See Also
<a name="API_GitLabDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/GitLabDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/GitLabDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/GitLabDetails)
