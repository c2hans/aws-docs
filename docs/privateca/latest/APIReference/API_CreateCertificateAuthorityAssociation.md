---
source_url: https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthorityAssociation.html
---

# CreateCertificateAuthorityAssociation

Associates an AWS resource with a service-affiliated private certificate authority (CA), authorizing the affiliated AWS service to use the CA to issue certificates for that resource. The association is identified by the private CA and the Amazon Resource Name (ARN) of the associated resource. This operation is idempotent; associating a resource that is already associated with the private CA succeeds.

## Request Syntax
<a name="API_CreateCertificateAuthorityAssociation_RequestSyntax"></a>

```
{
   "AssociatedResourceArn": "{{string}}",
   "CertificateAuthorityArn": "{{string}}"
}
```

## Request Parameters
<a name="API_CreateCertificateAuthorityAssociation_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [AssociatedResourceArn](#API_CreateCertificateAuthorityAssociation_RequestSyntax) **   <a name="privateca-CreateCertificateAuthorityAssociation-request-AssociatedResourceArn"></a>
The Amazon Resource Name (ARN) of the AWS resource to associate with the private CA.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 256.
Pattern: `arn:[a-z0-9][a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:([0-9]{0,12}|o-[a-z0-9]{10,32}):.+`
Required: Yes

 ** [CertificateAuthorityArn](#API_CreateCertificateAuthorityAssociation_RequestSyntax) **   <a name="privateca-CreateCertificateAuthorityAssociation-request-CertificateAuthorityArn"></a>
The Amazon Resource Name (ARN) of the service-affiliated private CA to associate the resource with.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: Yes

## Response Elements
<a name="API_CreateCertificateAuthorityAssociation_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_CreateCertificateAuthorityAssociation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** ConflictException **
The request was rejected because it conflicts with the current state of the specified resource.
 ** resourceId **
The identifier of the resource involved in the conflict.
HTTP Status Code: 400

 ** InvalidArgsException **
One or more of the specified arguments was not valid.
HTTP Status Code: 400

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
<a name="API_CreateCertificateAuthorityAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-pca-2017-08-22/CreateCertificateAuthorityAssociation)
