---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_GitLabDetails.html
---

# GitLabDetails

Details for a GitLab integration.

## Contents
<a name="API_GitLabDetails_Contents"></a>

 ** instanceUrl **   <a name="continuum-Type-GitLabDetails-instanceUrl"></a>
The HTTPS base URL of the GitLab instance.
Type: String
Length Constraints: Minimum length of 9. Maximum length of 2083.
Pattern: `https://\S+`
Required: Yes

 ** targetPath **   <a name="continuum-Type-GitLabDetails-targetPath"></a>
The group or project path the integration targets.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Pattern: `[A-Za-z0-9][A-Za-z0-9._\-]*(/[A-Za-z0-9][A-Za-z0-9._\-]*)*`
Required: Yes

 ** targetType **   <a name="continuum-Type-GitLabDetails-targetType"></a>
Whether the integration targets a group or a single project.
Type: String
Valid Values: `GROUP | PROJECT`
Required: Yes

 ** tokenRotation **   <a name="continuum-Type-GitLabDetails-tokenRotation"></a>
How the integration's access token is rotated. AUTOMATIC only when the pasted token had the self-rotate scope and rotation was opted in at installation time.
Type: String
Valid Values: `AUTOMATIC | NONE`
Required: Yes

 ** expiresAt **   <a name="continuum-Type-GitLabDetails-expiresAt"></a>
The expiry of the stored access token, for non-rotating tokens only. A rotated token's original expiry is stale, so this is omitted when tokenRotation is AUTOMATIC.
Type: Timestamp
Required: No

## See Also
<a name="API_GitLabDetails_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/GitLabDetails)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/GitLabDetails)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/GitLabDetails)
