---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_AcmCertificateArnPredicate.html
---

# AcmCertificateArnPredicate

An ACM certificate ARN, and which of its certificates to match. An ARN the inventory has not collected matches nothing.

## Contents
<a name="API_AcmCertificateArnPredicate_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** Match **   <a name="ACM-Type-AcmCertificateArnPredicate-Match"></a>
Which of the ACM certificate's certificates to match.
Type: String
Valid Values: `CURRENT | ANY`
Required: Yes

 ** Value **   <a name="ACM-Type-AcmCertificateArnPredicate-Value"></a>
The ARN of the ACM certificate.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: Yes

## See Also
<a name="API_AcmCertificateArnPredicate_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/AcmCertificateArnPredicate)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/AcmCertificateArnPredicate)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/AcmCertificateArnPredicate)
