---
source_url: https://docs.aws.amazon.com/IAM/latest/APIReference/API_WorkloadIdentityPrivateCa.html
---

# WorkloadIdentityPrivateCa

Contains an AWS Private CA certificate authority, identified by its ID and its owning account.

## Contents
<a name="API_WorkloadIdentityPrivateCa_Contents"></a>

 ** AccountId **
The account that owns the certificate authority. You must specify it even when the certificate authority is in your own account.
Type: String
Pattern: `\d{12}`
Required: Yes

 ** CertificateAuthorityId **
The certificate authority's ID, which is the last segment of its Amazon Resource Name (ARN), for example `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. IAM looks the certificate authority up in the AWS Region of the IAM endpoint you call.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `^[a-zA-Z0-9_-]+$`
Required: Yes

## See Also
<a name="API_WorkloadIdentityPrivateCa_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/iam-2010-05-08/WorkloadIdentityPrivateCa)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/iam-2010-05-08/WorkloadIdentityPrivateCa)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/iam-2010-05-08/WorkloadIdentityPrivateCa)
