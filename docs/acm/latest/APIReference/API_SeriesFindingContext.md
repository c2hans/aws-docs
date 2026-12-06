---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_SeriesFindingContext.html
---

# SeriesFindingContext

The ACM certificate a finding was evaluated on.

## Contents
<a name="API_SeriesFindingContext_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** AccountId **   <a name="ACM-Type-SeriesFindingContext-AccountId"></a>
The account that holds the ACM certificate.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

 ** CertificateArn **   <a name="ACM-Type-SeriesFindingContext-CertificateArn"></a>
The ARN of the ACM certificate.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: Yes

 ** Region **   <a name="ACM-Type-SeriesFindingContext-Region"></a>
The Region of the ACM certificate.
Type: String
Length Constraints: Minimum length of 6. Maximum length of 32.
Pattern: `[a-z]{2,4}(-[a-z]+)+-[0-9]+`
Required: Yes

## See Also
<a name="API_SeriesFindingContext_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/SeriesFindingContext)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/SeriesFindingContext)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/SeriesFindingContext)
