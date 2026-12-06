---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryFilterPredicate.html
---

# InventoryFilterPredicate

One condition on a certificate. Set exactly one member.

## Contents
<a name="API_InventoryFilterPredicate_Contents"></a>

**Note**
In the following list, the required parameters are described first.

**Important**
This data type is a UNION, so only one of the following members can be specified when used or returned.

 ** AccountId **   <a name="ACM-Type-InventoryFilterPredicate-AccountId"></a>
Matches certificates with a related resource in this account.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: No

 ** AcmCertificateArn **   <a name="ACM-Type-InventoryFilterPredicate-AcmCertificateArn"></a>
Matches certificates by the ARN of a related ACM certificate. It can match:
+ The certificate the ACM certificate holds now.
+ Every certificate the ACM certificate has held.
Type: [AcmCertificateArnPredicate](API_AcmCertificateArnPredicate.md) object
Required: No

 ** Domain **   <a name="ACM-Type-InventoryFilterPredicate-Domain"></a>
Matches the certificate's DNS subject alternative names and subject common name, without regard to case.
Type: [DomainPredicate](API_DomainPredicate.md) object
Required: No

 ** HighestFindingSeverity **   <a name="ACM-Type-InventoryFilterPredicate-HighestFindingSeverity"></a>
Matches the certificate's `HighestFindingSeverity`. `NOT_EVALUATED` matches exactly the certificates whose findings have not been evaluated yet.
Type: String
Valid Values: `CRITICAL | HIGH | MEDIUM | LOW | INFORMATIONAL | HEALTHY | NOT_APPLICABLE | NOT_EVALUATED`
Required: No

 ** Identifier **   <a name="ACM-Type-InventoryFilterPredicate-Identifier"></a>
Matches one certificate by its identifier. Used alone, it looks up a single certificate.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: No

 ** IssuanceType **   <a name="ACM-Type-InventoryFilterPredicate-IssuanceType"></a>
Matches the certificate's `X509Details.IssuanceType`, not the issuance type of a related resource.
Type: String
Valid Values: `AMAZON_ISSUED | PRIVATE_CA_ISSUED | IMPORTED | EXTERNAL | PRIVATE_CA_DIRECT`
Required: No

 ** Issuer **   <a name="ACM-Type-InventoryFilterPredicate-Issuer"></a>
Matches the certificate's `X509Details.Issuer` distinguished name exactly, including case. It does not match a certificate authority ARN. To match part of the name, use `IssuerWords`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** IssuerWords **   <a name="ACM-Type-InventoryFilterPredicate-IssuerWords"></a>
Matches certificates whose `X509Details.Issuer` distinguished name contains every word of the value, in any order and in any case. Each word must match a whole word of the name. For example, amazon rsa matches CN=Amazon RSA 2048 M03,O=Amazon,C=US, but amaz does not.
The value holds 1 to 64 words, and the `IssuerWords` values of one filter hold at most 512 words in total.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1024.
Required: No

 ** KeyAlgorithm **   <a name="ACM-Type-InventoryFilterPredicate-KeyAlgorithm"></a>
Matches the certificate's key algorithm.
Type: String
Valid Values: `RSA_1024 | RSA_2048 | RSA_3072 | RSA_4096 | EC_prime256v1 | EC_secp384r1 | EC_secp521r1 | ED25519 | ED448 | OTHER`
Required: No

 ** MaterialType **   <a name="ACM-Type-InventoryFilterPredicate-MaterialType"></a>
Matches the certificate's material type.
Type: String
Valid Values: `X509_CERTIFICATE`
Required: No

 ** NotAfter **   <a name="ACM-Type-InventoryFilterPredicate-NotAfter"></a>
Matches certificates whose `NotAfter` falls in the range.
Type: [InventoryTimeRange](API_InventoryTimeRange.md) object
Required: No

 ** PcaCertificateArn **   <a name="ACM-Type-InventoryFilterPredicate-PcaCertificateArn"></a>
Matches the certificate that AWS Private Certificate Authority (AWS Private CA) issued with this certificate ARN. The ARN is compared exactly, case included, as AWS Private CA reports it.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:certificate-authority/[\w+=,.@-]+/certificate/[\w+=,.@-]+`
Required: No

 ** PcaCertificateAuthorityArn **   <a name="ACM-Type-InventoryFilterPredicate-PcaCertificateAuthorityArn"></a>
Matches certificates by the ARN of a related AWS Private CA certificate authority. It can match:
+ The certificates it issued.
+ Its own certificate.
Type: [PrivateCaCertificateAuthorityArnPredicate](API_PrivateCaCertificateAuthorityArnPredicate.md) object
Required: No

 ** Region **   <a name="ACM-Type-InventoryFilterPredicate-Region"></a>
Matches certificates with a related resource in this Region. When you combine it with `AccountId`, the account and the Region can come from different related resources.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 32.
Pattern: `[a-z]{2,4}(-[a-z]+)+-[0-9]+`
Required: No

 ** RelatedResourceType **   <a name="ACM-Type-InventoryFilterPredicate-RelatedResourceType"></a>
Matches certificates with a related resource of this type. Usage targets, such as load balancers, are not related resources.
Type: String
Valid Values: `ACM_CERTIFICATE | PCA_CERTIFICATE | PCA_CERTIFICATE_AUTHORITY`
Required: No

 ** SignatureAlgorithm **   <a name="ACM-Type-InventoryFilterPredicate-SignatureAlgorithm"></a>
Matches the certificate's `X509Details.SignatureAlgorithm`, such as SHA256WITHRSA. The whole value is compared, without regard to case.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

 ** UsageStatus **   <a name="ACM-Type-InventoryFilterPredicate-UsageStatus"></a>
Matches certificates by observed usage:
+  `IN_USE`: certificates observed in use.
+  `NOT_IN_USE`: certificates with no observed usages.
Type: String
Valid Values: `IN_USE | NOT_IN_USE`
Required: No

## See Also
<a name="API_InventoryFilterPredicate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryFilterPredicate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryFilterPredicate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryFilterPredicate)
