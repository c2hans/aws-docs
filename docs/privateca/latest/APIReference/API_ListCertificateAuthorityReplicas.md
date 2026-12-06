---
source_url: https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorityReplicas.html
---

# ListCertificateAuthorityReplicas

Lists the replicas of a multi-Region private certificate authority (CA). Call this operation in the Region of the primary CA, and specify the ARN of the primary CA. The response does not include deleted replicas. We recommend using pagination to ensure that the operation returns quickly and successfully. To retrieve additional replicas, use the `NextToken` value from the response in a subsequent request.

## Request Syntax
<a name="API_ListCertificateAuthorityReplicas_RequestSyntax"></a>

```
{
   "CertificateAuthorityArn": "{{string}}",
   "MaxResults": {{number}},
   "NextToken": "{{string}}"
}
```

## Request Parameters
<a name="API_ListCertificateAuthorityReplicas_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [CertificateAuthorityArn](#API_ListCertificateAuthorityReplicas_RequestSyntax) **   <a name="privateca-ListCertificateAuthorityReplicas-request-CertificateAuthorityArn"></a>
The Amazon Resource Name (ARN) of the primary CA whose replicas you want to list. This must be of the form:
 `arn:aws:acm-pca:region:account:certificate-authority/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 `
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: Yes

 ** [MaxResults](#API_ListCertificateAuthorityReplicas_RequestSyntax) **   <a name="privateca-ListCertificateAuthorityReplicas-request-MaxResults"></a>
The maximum number of replicas to return on each page. If more replicas exist, the response includes a `NextToken` value that you can use in a subsequent request to retrieve them.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** [NextToken](#API_ListCertificateAuthorityReplicas_RequestSyntax) **   <a name="privateca-ListCertificateAuthorityReplicas-request-NextToken"></a>
Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 43739.
Required: No

## Response Syntax
<a name="API_ListCertificateAuthorityReplicas_ResponseSyntax"></a>

```
{
   "NextToken": "string",
   "Replicas": [
      {
         "Arn": "string",
         "FailureReason": "string",
         "Region": "string",
         "Status": "string"
      }
   ]
}
```

## Response Elements
<a name="API_ListCertificateAuthorityReplicas_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [NextToken](#API_ListCertificateAuthorityReplicas_ResponseSyntax) **   <a name="privateca-ListCertificateAuthorityReplicas-response-NextToken"></a>
When the list is truncated, the response includes this value. To retrieve the next page, pass it as the `NextToken` parameter in a subsequent request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 43739.

 ** [Replicas](#API_ListCertificateAuthorityReplicas_ResponseSyntax) **   <a name="privateca-ListCertificateAuthorityReplicas-response-Replicas"></a>
Summary information about each replica of the primary CA.
Type: Array of [Replica](API_Replica.md) objects

## Errors
<a name="API_ListCertificateAuthorityReplicas_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** InvalidArgsException **
One or more of the specified arguments was not valid.
HTTP Status Code: 400

 ** InvalidArnException **
The requested Amazon Resource Name (ARN) does not refer to an existing resource.
HTTP Status Code: 400

 ** InvalidNextTokenException **
The token specified in the `NextToken` argument is not valid. Use the token returned from your previous call to [ListCertificateAuthorities](https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorities.html).
HTTP Status Code: 400

 ** ResourceNotFoundException **
A resource such as a private CA, S3 bucket, certificate, audit report, or policy cannot be found.
HTTP Status Code: 400

## See Also
<a name="API_ListCertificateAuthorityReplicas_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-pca-2017-08-22/ListCertificateAuthorityReplicas)
