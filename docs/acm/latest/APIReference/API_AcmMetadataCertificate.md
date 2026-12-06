---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_AcmMetadataCertificate.html
---

# AcmMetadataCertificate

What the ACM [DescribeCertificate](API_DescribeCertificate.md) operation reported for an ACM certificate when the inventory read it. Members keep the names ACM uses in [CertificateDetail](API_CertificateDetail.md), and are absent when ACM did not report them. `UpdatedAt` is when the inventory read the certificate.

## Contents
<a name="API_AcmMetadataCertificate_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** UpdatedAt **   <a name="ACM-Type-AcmMetadataCertificate-UpdatedAt"></a>
When the inventory last read this from ACM, in UTC. This is the inventory's time, not a time ACM reports. The `UpdatedAt` members of `RenewalSummary` and `UpdateSummary` are times ACM reports.
Type: Timestamp
Required: Yes

 ** AcmeAccountId **   <a name="ACM-Type-AcmMetadataCertificate-AcmeAccountId"></a>
The ACME account that requested the certificate, when ACM issued it through ACME. Absent otherwise.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Required: No

 ** AcmeEndpointArn **   <a name="ACM-Type-AcmMetadataCertificate-AcmeEndpointArn"></a>
The ACME endpoint ARN the certificate was issued through, when ACM issued it through ACME. Absent otherwise.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]{12}:acme-endpoint/.+`
Required: No

 ** CertificateAuthorityArn **   <a name="ACM-Type-AcmMetadataCertificate-CertificateAuthorityArn"></a>
ACM `CertificateAuthorityArn`: the AWS Private Certificate Authority (AWS Private CA) certificate authority that issued the certificate. Present only when `Type` is `PRIVATE`.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: No

 ** CertificateKeyPairOrigin **   <a name="ACM-Type-AcmMetadataCertificate-CertificateKeyPairOrigin"></a>
ACM `CertificateKeyPairOrigin`: where the certificate's key pair came from.
Type: String
Valid Values: `AWS_MANAGED | ACME | CUSTOMER_PROVIDED`
Required: No

 ** CreatedAt **   <a name="ACM-Type-AcmMetadataCertificate-CreatedAt"></a>
ACM `CreatedAt`: when the certificate was requested from ACM. Absent when ACM did not return it.
Type: Timestamp
Required: No

 ** DomainName **   <a name="ACM-Type-AcmMetadataCertificate-DomainName"></a>
ACM `DomainName`: the certificate's primary domain name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 253.
Required: No

 ** ImportedAt **   <a name="ACM-Type-AcmMetadataCertificate-ImportedAt"></a>
ACM `ImportedAt`: when the certificate was imported. Present only when `Type` is `IMPORTED`.
Type: Timestamp
Required: No

 ** InUseByCount **   <a name="ACM-Type-AcmMetadataCertificate-InUseByCount"></a>
The number of AWS resources in the certificate's InUseBy list in ACM, when the inventory last read it.
Type: Long
Valid Range: Minimum value of 0.
Required: No

 ** IssuedAt **   <a name="ACM-Type-AcmMetadataCertificate-IssuedAt"></a>
ACM `IssuedAt`: when ACM issued the certificate. Present only when `Type` is `AMAZON_ISSUED`.
Type: Timestamp
Required: No

 ** ManagedBy **   <a name="ACM-Type-AcmMetadataCertificate-ManagedBy"></a>
ACM `ManagedBy`: the service that manages the certificate. Absent when no service manages it.
Type: String
Valid Values: `CLOUDFRONT`
Required: No

 ** NotAfter **   <a name="ACM-Type-AcmMetadataCertificate-NotAfter"></a>
ACM `NotAfter`: the end of the validity period of the certificate the ACM certificate holds.
Type: Timestamp
Required: No

 ** Options **   <a name="ACM-Type-AcmMetadataCertificate-Options"></a>
ACM `Options`: the export and validation options.
Type: [AcmMetadataCertificateOptions](API_AcmMetadataCertificateOptions.md) object
Required: No

 ** RenewalEligibility **   <a name="ACM-Type-AcmMetadataCertificate-RenewalEligibility"></a>
ACM `RenewalEligibility`: whether ACM can renew the certificate.
Type: String
Valid Values: `ELIGIBLE | INELIGIBLE`
Required: No

 ** RenewalSummary **   <a name="ACM-Type-AcmMetadataCertificate-RenewalSummary"></a>
ACM `RenewalSummary`, without its domain validation details. Present only when ACM reports a renewal.
Type: [AcmRenewalSummary](API_AcmRenewalSummary.md) object
Required: No

 ** RevocationReason **   <a name="ACM-Type-AcmMetadataCertificate-RevocationReason"></a>
ACM `RevocationReason`. Present only when `Status` is `REVOKED`.
Type: String
Valid Values: `UNSPECIFIED | KEY_COMPROMISE | CA_COMPROMISE | AFFILIATION_CHANGED | SUPERCEDED | SUPERSEDED | CESSATION_OF_OPERATION | CERTIFICATE_HOLD | REMOVE_FROM_CRL | PRIVILEGE_WITHDRAWN | A_A_COMPROMISE`
Required: No

 ** RevokedAt **   <a name="ACM-Type-AcmMetadataCertificate-RevokedAt"></a>
ACM `RevokedAt`: when the certificate was revoked. Present only when `Status` is `REVOKED`.
Type: Timestamp
Required: No

 ** Serial **   <a name="ACM-Type-AcmMetadataCertificate-Serial"></a>
ACM `Serial`: the serial number of the certificate the ACM certificate holds.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 128.
Required: No

 ** Status **   <a name="ACM-Type-AcmMetadataCertificate-Status"></a>
ACM `Status`: where the certificate is in its lifecycle. Some values might never appear here, because the inventory records only the certificates it tracks.
Type: String
Valid Values: `PENDING_VALIDATION | ISSUED | INACTIVE | EXPIRED | VALIDATION_TIMED_OUT | REVOKED | FAILED`
Required: No

 ** Type **   <a name="ACM-Type-AcmMetadataCertificate-Type"></a>
ACM `Type`: how ACM holds the certificate.
Type: String
Valid Values: `IMPORTED | AMAZON_ISSUED | PRIVATE`
Required: No

 ** UpdateSummary **   <a name="ACM-Type-AcmMetadataCertificate-UpdateSummary"></a>
ACM `UpdateSummary`, without its domain validation details. It is the last requested change to the certificate, such as a new validation method. Present only when ACM reports one.
Type: [AcmUpdateSummary](API_AcmUpdateSummary.md) object
Required: No

## See Also
<a name="API_AcmMetadataCertificate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/AcmMetadataCertificate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/AcmMetadataCertificate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/AcmMetadataCertificate)
