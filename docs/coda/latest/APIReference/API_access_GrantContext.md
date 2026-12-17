---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_access_GrantContext.html
---

# GrantContext

The values that you present to the AWS STS AssumeRole operation to assume a capability grant's role, with the role that they are bound to and their expiration time.

## Contents
<a name="API_access_GrantContext_Contents"></a>

 ** ExpiresAt **   <a name="CODA-Type-access_GrantContext-ExpiresAt"></a>
The date and time when the grant context expires. Present the grant context to AssumeRole before this time.
Type: Timestamp
Required: Yes

 ** ProvidedContext **   <a name="CODA-Type-access_GrantContext-ProvidedContext"></a>
The entry to pass in `ProvidedContexts` on AssumeRole.
Type: [ProvidedContext](API_access_ProvidedContext.md) object
Required: Yes

 ** RequestId **   <a name="CODA-Type-access_GrantContext-RequestId"></a>
The request ID of the IssueGrantContext call, which is also the `x-amzn-RequestId` response header and the `requestID` of the call's AWS CloudTrail event. Use this value to correlate the AssumeRole call with that event.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9-]{1,64}`
Required: Yes

 ** RoleArn **   <a name="CODA-Type-access_GrantContext-RoleArn"></a>
The ARN of the role to assume. The grant context is valid only for this role.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:iam::[0-9]{12}:role/.+`
Required: Yes

## See Also
<a name="API_access_GrantContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-access-2026-10-07/GrantContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-access-2026-10-07/GrantContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-access-2026-10-07/GrantContext)
