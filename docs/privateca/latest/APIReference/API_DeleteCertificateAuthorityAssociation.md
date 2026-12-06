---
source_url: https://docs.aws.amazon.com/privateca/latest/APIReference/API_DeleteCertificateAuthorityAssociation.html
---

# DeleteCertificateAuthorityAssociation

Removes the association between an AWS resource and a service-affiliated private certificate authority (CA). After the association is removed, the affiliated AWS service can no longer use the CA to issue certificates for that resource. This operation is idempotent; removing an association that does not exist succeeds.

## Request Syntax
<a name="API_DeleteCertificateAuthorityAssociation_RequestSyntax"></a>

```
{
   "AssociatedResourceArn": "{{string}}",
   "CertificateAuthorityArn": "{{string}}"
}
```

## Request Parameters
<a name="API_DeleteCertificateAuthorityAssociation_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [AssociatedResourceArn](#API_DeleteCertificateAuthorityAssociation_RequestSyntax) **   <a name="privateca-DeleteCertificateAuthorityAssociation-request-AssociatedResourceArn"></a>
The Amazon Resource Name (ARN) of the associated AWS resource to remove.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 256.
Pattern: `arn:[a-z0-9][a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:([0-9]{0,12}|o-[a-z0-9]{10,32}):.+`
Required: Yes

 ** [CertificateAuthorityArn](#API_DeleteCertificateAuthorityAssociation_RequestSyntax) **   <a name="privateca-DeleteCertificateAuthorityAssociation-request-CertificateAuthorityArn"></a>
The Amazon Resource Name (ARN) of the service-affiliated private CA whose association you want to remove.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: Yes

## Response Elements
<a name="API_DeleteCertificateAuthorityAssociation_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_DeleteCertificateAuthorityAssociation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** InvalidArnException **
The requested Amazon Resource Name (ARN) does not refer to an existing resource.
HTTP Status Code: 400

 ** InvalidStateException **
The state of the private CA does not allow this action to occur.
HTTP Status Code: 400

 ** ResourceNotFoundException **
A resource such as a private CA, S3 bucket, certificate, audit report, or policy cannot be found.
HTTP Status Code: 400

## See Also
<a name="API_DeleteCertificateAuthorityAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-pca-2017-08-22/DeleteCertificateAuthorityAssociation)
