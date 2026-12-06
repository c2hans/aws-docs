---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_InventoryX509Details.html
---

# InventoryX509Details

Details of an X.509 certificate.

## Contents
<a name="API_InventoryX509Details_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** IssuanceType **   <a name="ACM-Type-InventoryX509Details-IssuanceType"></a>
How the certificate was issued or brought into AWS.
Type: String
Valid Values: `AMAZON_ISSUED | PRIVATE_CA_ISSUED | IMPORTED | EXTERNAL | PRIVATE_CA_DIRECT`
Required: Yes

 ** Issuer **   <a name="ACM-Type-InventoryX509Details-Issuer"></a>
The issuer distinguished name, exactly as in the certificate.
Type: String
Required: Yes

 ** KeyAlgorithm **   <a name="ACM-Type-InventoryX509Details-KeyAlgorithm"></a>
The algorithm of the certificate's public key.
Type: String
Valid Values: `RSA_1024 | RSA_2048 | RSA_3072 | RSA_4096 | EC_prime256v1 | EC_secp384r1 | EC_secp521r1 | ED25519 | ED448 | OTHER`
Required: Yes

 ** NotAfter **   <a name="ACM-Type-InventoryX509Details-NotAfter"></a>
The end of the validity period.
Type: Timestamp
Required: Yes

 ** NotBefore **   <a name="ACM-Type-InventoryX509Details-NotBefore"></a>
The start of the validity period.
Type: Timestamp
Required: Yes

 ** SerialNumber **   <a name="ACM-Type-InventoryX509Details-SerialNumber"></a>
The serial number. Its format is not guaranteed: compare it, but do not parse it. Its format can differ from the format ACM or AWS Private CA reports for the same certificate.
Type: String
Required: Yes

 ** SubjectAlternativeNames **   <a name="ACM-Type-InventoryX509Details-SubjectAlternativeNames"></a>
The subject alternative names.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 1000 items.
Required: Yes

 ** KeySizeBits **   <a name="ACM-Type-InventoryX509Details-KeySizeBits"></a>
The size of the public key in bits.
Type: Integer
Valid Range: Minimum value of 1.
Required: No

 ** SignatureAlgorithm **   <a name="ACM-Type-InventoryX509Details-SignatureAlgorithm"></a>
The algorithm the issuer used to sign the certificate, such as SHA256WITHRSA. Absent when it was not recorded.
Type: String
Required: No

## See Also
<a name="API_InventoryX509Details_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/InventoryX509Details)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/InventoryX509Details)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/InventoryX509Details)
