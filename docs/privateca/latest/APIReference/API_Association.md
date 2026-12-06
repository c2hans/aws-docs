---
source_url: https://docs.aws.amazon.com/privateca/latest/APIReference/API_Association.html
---

# Association

Represents an association between a service-affiliated private certificate authority (CA) and an AWS resource. The affiliated AWS service uses the private CA to issue certificates for the associated resource.

## Contents
<a name="API_Association_Contents"></a>

 ** AssociatedResourceArn **   <a name="privateca-Type-Association-AssociatedResourceArn"></a>
The Amazon Resource Name (ARN) of the AWS resource associated with the private CA.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 256.
Pattern: `arn:[a-z0-9][a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:([0-9]{0,12}|o-[a-z0-9]{10,32}):.+`
Required: No

 ** CertificateAuthorityArn **   <a name="privateca-Type-Association-CertificateAuthorityArn"></a>
The Amazon Resource Name (ARN) of the service-affiliated private CA.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: No

 ** CreatedAt **   <a name="privateca-Type-Association-CreatedAt"></a>
The date and time at which the association was created.
Type: Timestamp
Required: No

## See Also
<a name="API_Association_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-pca-2017-08-22/Association)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-pca-2017-08-22/Association)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-pca-2017-08-22/Association)
