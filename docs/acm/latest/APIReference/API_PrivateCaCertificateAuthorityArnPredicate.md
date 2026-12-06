---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_PrivateCaCertificateAuthorityArnPredicate.html
---

# PrivateCaCertificateAuthorityArnPredicate

An AWS Private CA certificate authority ARN, and how certificates relate to it. An ARN the inventory has not collected matches nothing.

## Contents
<a name="API_PrivateCaCertificateAuthorityArnPredicate_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Relationship **   <a name="ACM-Type-PrivateCaCertificateAuthorityArnPredicate-Relationship"></a>
How a matching certificate relates to the certificate authority.
Type: String
Valid Values: `ISSUED_BY | CA_CERTIFICATE`
Required: Yes

 ** Value **   <a name="ACM-Type-PrivateCaCertificateAuthorityArnPredicate-Value"></a>
The ARN of the AWS Private CA certificate authority.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: Yes

## See Also
<a name="API_PrivateCaCertificateAuthorityArnPredicate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/PrivateCaCertificateAuthorityArnPredicate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/PrivateCaCertificateAuthorityArnPredicate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/PrivateCaCertificateAuthorityArnPredicate)
