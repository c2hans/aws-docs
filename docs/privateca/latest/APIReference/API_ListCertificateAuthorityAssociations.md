---
source_url: https://docs.aws.amazon.com/privateca/latest/APIReference/API_ListCertificateAuthorityAssociations.html
---

# ListCertificateAuthorityAssociations

Lists the resource associations for a service-affiliated private certificate authority (CA). Each entry pairs the private CA with an associated AWS resource. The results can be paginated.

## Request Syntax
<a name="API_ListCertificateAuthorityAssociations_RequestSyntax"></a>

```
{
   "CertificateAuthorityArn": "{{string}}",
   "MaxResults": {{number}},
   "NextToken": "{{string}}"
}
```

## Request Parameters
<a name="API_ListCertificateAuthorityAssociations_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

 ** [CertificateAuthorityArn](#API_ListCertificateAuthorityAssociations_RequestSyntax) **   <a name="privateca-ListCertificateAuthorityAssociations-request-CertificateAuthorityArn"></a>
The Amazon Resource Name (ARN) of the service-affiliated private CA whose associations you want to list.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: Yes

 ** [MaxResults](#API_ListCertificateAuthorityAssociations_RequestSyntax) **   <a name="privateca-ListCertificateAuthorityAssociations-request-MaxResults"></a>
Use this parameter when paginating results to specify the maximum number of associations to return in the response on each page. If additional associations exist beyond the number you specify, the `NextToken` element is sent in the response. Use this `NextToken` value in a subsequent request to retrieve additional associations.
Type: Integer
Valid Range: Minimum value of 1. Maximum value of 1000.
Required: No

 ** [NextToken](#API_ListCertificateAuthorityAssociations_RequestSyntax) **   <a name="privateca-ListCertificateAuthorityAssociations-request-NextToken"></a>
Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the `NextToken` parameter from the response you just received.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 43739.
Required: No

## Response Syntax
<a name="API_ListCertificateAuthorityAssociations_ResponseSyntax"></a>

```
{
   "Associations": [
      {
         "AssociatedResourceArn": "string",
         "CertificateAuthorityArn": "string",
         "CreatedAt": number
      }
   ],
   "NextToken": "string",
   "ServiceAffiliation": {
      "ServiceAffiliationCode": "string"
   }
}
```

## Response Elements
<a name="API_ListCertificateAuthorityAssociations_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [Associations](#API_ListCertificateAuthorityAssociations_ResponseSyntax) **   <a name="privateca-ListCertificateAuthorityAssociations-response-Associations"></a>
Summary information about each AWS resource associated with the private CA.
Type: Array of [Association](API_Association.md) objects

 ** [NextToken](#API_ListCertificateAuthorityAssociations_ResponseSyntax) **   <a name="privateca-ListCertificateAuthorityAssociations-response-NextToken"></a>
When the list is truncated, this value is present and should be used for the `NextToken` parameter in a subsequent pagination request.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 43739.

 ** [ServiceAffiliation](#API_ListCertificateAuthorityAssociations_ResponseSyntax) **   <a name="privateca-ListCertificateAuthorityAssociations-response-ServiceAffiliation"></a>
Service-affiliation details for the CA whose associations are listed. Present only when the CA is service-affiliated.
Type: [ServiceAffiliation](API_ServiceAffiliation.md) object

## Errors
<a name="API_ListCertificateAuthorityAssociations_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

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
<a name="API_ListCertificateAuthorityAssociations_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-pca-2017-08-22/ListCertificateAuthorityAssociations)
