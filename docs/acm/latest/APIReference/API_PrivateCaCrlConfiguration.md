---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_PrivateCaCrlConfiguration.html
---

# PrivateCaCrlConfiguration

A certificate authority's certificate revocation list (CRL) configuration. For details, see `CrlConfiguration` in the AWS Private CA API Reference.

## Contents
<a name="API_PrivateCaCrlConfiguration_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Enabled **   <a name="ACM-Type-PrivateCaCrlConfiguration-Enabled"></a>
Specifies whether the certificate authority publishes a CRL.
Type: Boolean
Required: Yes

 ** CrlDistributionPointExtensionConfiguration **   <a name="ACM-Type-PrivateCaCrlConfiguration-CrlDistributionPointExtensionConfiguration"></a>
Specifies whether certificates the certificate authority issues name the CRL distribution point.
Type: [PrivateCaCrlDistributionPointExtensionConfiguration](API_PrivateCaCrlDistributionPointExtensionConfiguration.md) object
Required: No

 ** CrlType **   <a name="ACM-Type-PrivateCaCrlConfiguration-CrlType"></a>
Whether the certificate authority publishes one complete CRL or partitioned CRLs.
Type: String
Valid Values: `COMPLETE | PARTITIONED`
Required: No

 ** CustomCname **   <a name="ACM-Type-PrivateCaCrlConfiguration-CustomCname"></a>
A DNS name that certificates name as the CRL distribution point in place of the Amazon S3 bucket's name.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 253.
Pattern: `[-a-zA-Z0-9;/?:@&=+$,%_.!~*()']*`
Required: No

 ** CustomPath **   <a name="ACM-Type-PrivateCaCrlConfiguration-CustomPath"></a>
The path of the CRL in the Amazon S3 bucket.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 253.
Pattern: `(/|[-a-zA-Z0-9;?:@&=+$,%_.!~*()']+(/[-a-zA-Z0-9;?:@&=+$,%_.!~*()']+)*)`
Required: No

 ** ExpirationInDays **   <a name="ACM-Type-PrivateCaCrlConfiguration-ExpirationInDays"></a>
How many days a published CRL is valid, 1 to 5,000.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 5000.
Required: No

 ** S3ObjectAcl **   <a name="ACM-Type-PrivateCaCrlConfiguration-S3ObjectAcl"></a>
Who can read the CRL object in the Amazon S3 bucket.
Type: String
Valid Values: `PUBLIC_READ | BUCKET_OWNER_FULL_CONTROL`
Required: No

## See Also
<a name="API_PrivateCaCrlConfiguration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/PrivateCaCrlConfiguration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/PrivateCaCrlConfiguration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/PrivateCaCrlConfiguration)
