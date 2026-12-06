---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_PrivateCaMetadataCertificateAuthority.html
---

# PrivateCaMetadataCertificateAuthority

What the AWS Private CA DescribeCertificateAuthority operation reported for a certificate authority when the inventory read it. Members keep the names AWS Private CA uses, and are absent when it did not report them.

## Contents
<a name="API_PrivateCaMetadataCertificateAuthority_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** UpdatedAt **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-UpdatedAt"></a>
When the inventory last read this from AWS Private CA, in UTC. This is the inventory's time, not a time AWS Private CA reports.
Type: Timestamp
Required: Yes

 ** CreatedAt **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-CreatedAt"></a>
 AWS Private CA `CreatedAt`: when the certificate authority was created.
Type: Timestamp
Required: No

 ** KeyStorageSecurityStandard **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-KeyStorageSecurityStandard"></a>
 AWS Private CA `KeyStorageSecurityStandard`: how the certificate authority's private key is stored.
Type: String
Valid Values: `FIPS_140_2_LEVEL_2_OR_HIGHER | FIPS_140_2_LEVEL_3_OR_HIGHER | CCPC_LEVEL_1_OR_HIGHER`
Required: No

 ** LastStateChangeAt **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-LastStateChangeAt"></a>
 AWS Private CA `LastStateChangeAt`: when the certificate authority's `Status` last changed.
Type: Timestamp
Required: No

 ** NotAfter **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-NotAfter"></a>
 AWS Private CA `NotAfter`: the end of the validity period of the certificate authority's certificate.
Type: Timestamp
Required: No

 ** NotBefore **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-NotBefore"></a>
 AWS Private CA `NotBefore`: the start of the validity period of the certificate authority's certificate.
Type: Timestamp
Required: No

 ** RestorableUntil **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-RestorableUntil"></a>
 AWS Private CA `RestorableUntil`: until when a deleted certificate authority can be restored. Present only when `Status` is `DELETED`.
Type: Timestamp
Required: No

 ** Serial **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-Serial"></a>
 AWS Private CA `Serial`: the serial number of the certificate authority's certificate, as AWS Private CA reports it.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Required: No

 ** Status **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-Status"></a>
 AWS Private CA `Status`: where the certificate authority is in its lifecycle. Some values might never appear here, because the inventory records only the certificate authorities it tracks.
Type: String
Valid Values: `CREATING | PENDING_CERTIFICATE | ACTIVE | DELETED | DISABLED | EXPIRED | FAILED`
Required: No

 ** Type **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-Type"></a>
 AWS Private CA `Type`: root or subordinate.
Type: String
Valid Values: `ROOT | SUBORDINATE`
Required: No

 ** UsageMode **   <a name="ACM-Type-PrivateCaMetadataCertificateAuthority-UsageMode"></a>
 AWS Private CA `UsageMode`: what certificates the certificate authority issues.
Type: String
Valid Values: `GENERAL_PURPOSE | SHORT_LIVED_CERTIFICATE`
Required: No

## See Also
<a name="API_PrivateCaMetadataCertificateAuthority_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/PrivateCaMetadataCertificateAuthority)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/PrivateCaMetadataCertificateAuthority)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/PrivateCaMetadataCertificateAuthority)
