---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_access_ProvidedContext.html
---

# ProvidedContext

A context assertion and the context provider that issued it. Pass the two values together as an entry of `ProvidedContexts` on AssumeRole, under the same member names.

## Contents
<a name="API_access_ProvidedContext_Contents"></a>

 ** ContextAssertion **   <a name="CODA-Type-access_ProvidedContext-ContextAssertion"></a>
The signed, opaque assertion. Pass it through unaltered; any change invalidates it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 8192.
Required: Yes

 ** ProviderArn **   <a name="CODA-Type-access_ProvidedContext-ProviderArn"></a>
The ARN of the IAM CODA context provider for AWS STS.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:iam::[a-z0-9]*:contextProvider/[\w+=,.@-]+`
Required: Yes

## See Also
<a name="API_access_ProvidedContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-access-2026-10-07/ProvidedContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-access-2026-10-07/ProvidedContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-access-2026-10-07/ProvidedContext)
