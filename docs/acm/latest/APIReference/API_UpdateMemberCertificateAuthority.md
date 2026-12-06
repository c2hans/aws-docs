---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_UpdateMemberCertificateAuthority.html
---

# UpdateMemberCertificateAuthority

Updates the status or the revocation configuration of a private certificate authority (CA) in a member account of your organization. AWS Private CA applies the rules of its `UpdateCertificateAuthority` operation. A parameter you omit is unchanged. For more information, see [Manage certificates across your organization](https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate-actions.html).

You must call this operation from the organization's management account or its delegated administrator account. Call it in the organization's home Region, while certificate actions for organizations are on. The operation acts in the member account and Region that the certificate authority ARN names. If you call it from a Region other than the home Region, the operation returns `ResourceNotFoundException`, and the message names the home Region. If the Region in the ARN isn't enabled for the member account, it returns `ValidationException`. When AWS Private CA rejects the request in the member account, the operation returns `ResourceNotFoundException` if the certificate authority doesn't exist, `ConflictException` if its state doesn't allow the change, `ValidationException` if the request isn't valid, or `ThrottlingException` if the call is throttled. If the service-linked role in the member account doesn't allow the action, it returns `InternalServerException`. For more information, see [Manage certificates across your organization](https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate-actions.html).

## Request Syntax
<a name="API_UpdateMemberCertificateAuthority_RequestSyntax"></a>

```
{
   "CertificateAuthorityArn": "{{string}}",
   "RevocationConfiguration": {
      "CrlConfiguration": {
         "CrlDistributionPointExtensionConfiguration": {
            "OmitExtension": {{boolean}}
         },
         "CrlType": "{{string}}",
         "CustomCname": "{{string}}",
         "CustomPath": "{{string}}",
         "Enabled": {{boolean}},
         "ExpirationInDays": {{number}},
         "S3ObjectAcl": "{{string}}"
      },
      "OcspConfiguration": {
         "Enabled": {{boolean}},
         "OcspCustomCname": "{{string}}"
      }
   },
   "Status": "{{string}}"
}
```

## Request Parameters
<a name="API_UpdateMemberCertificateAuthority_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

**Note**
In the following list, the required parameters are described first.

 ** [CertificateAuthorityArn](#API_UpdateMemberCertificateAuthority_RequestSyntax) **   <a name="ACM-UpdateMemberCertificateAuthority-request-CertificateAuthorityArn"></a>
The ARN of the certificate authority to update.
Type: String
Length Constraints: Minimum length of 5. Maximum length of 200.
Pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: Yes

 ** [RevocationConfiguration](#API_UpdateMemberCertificateAuthority_RequestSyntax) **   <a name="ACM-UpdateMemberCertificateAuthority-request-RevocationConfiguration"></a>
The revocation configuration to set. If you omit it, the configuration is unchanged.
Type: [PrivateCaRevocationConfiguration](API_PrivateCaRevocationConfiguration.md) object
Required: No

 ** [Status](#API_UpdateMemberCertificateAuthority_RequestSyntax) **   <a name="ACM-UpdateMemberCertificateAuthority-request-Status"></a>
The status to set. If you omit it, the status is unchanged.
Type: String
Valid Values: `CREATING | PENDING_CERTIFICATE | ACTIVE | DELETED | DISABLED | EXPIRED | FAILED`
Required: No

## Response Elements
<a name="API_UpdateMemberCertificateAuthority_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_UpdateMemberCertificateAuthority_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have access required to perform this action.
HTTP Status Code: 400

 ** ConflictException **
You are trying to update a resource or configuration that is already being created or updated. Wait for the previous operation to finish and try again.
HTTP Status Code: 400

 ** InternalServerException **
The request processing has failed because of an unknown error, exception, or failure.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The specified certificate cannot be found in the caller's account or the caller's account cannot be found.
HTTP Status Code: 400

 ** ThrottlingException **
The request was denied because it exceeded a quota.
 ** throttlingReasons **
One or more reasons why the request was throttled.
HTTP Status Code: 400

 ** ValidationException **
The supplied input failed to satisfy constraints of an AWS service.
HTTP Status Code: 400

## See Also
<a name="API_UpdateMemberCertificateAuthority_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-2015-12-08/UpdateMemberCertificateAuthority)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-2015-12-08/UpdateMemberCertificateAuthority)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/UpdateMemberCertificateAuthority)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-2015-12-08/UpdateMemberCertificateAuthority)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/UpdateMemberCertificateAuthority)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-2015-12-08/UpdateMemberCertificateAuthority)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-2015-12-08/UpdateMemberCertificateAuthority)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-2015-12-08/UpdateMemberCertificateAuthority)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-2015-12-08/UpdateMemberCertificateAuthority)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/UpdateMemberCertificateAuthority)
