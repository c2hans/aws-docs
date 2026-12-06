---
source_url: https://docs.aws.amazon.com/acm/latest/APIReference/API_UpdateMemberCertificateOptions.html
---

# UpdateMemberCertificateOptions

Updates the options of an ACM certificate in a member account of your organization. ACM applies the rules of its [UpdateCertificateOptions](API_UpdateCertificateOptions.md) operation. An option you omit is unchanged.

You must call this operation from the organization's management account or its delegated administrator account. Call it in the organization's home Region, while certificate actions for organizations are on. It returns the same errors as [RenewMemberCertificate](API_RenewMemberCertificate.md).

## Request Syntax
<a name="API_UpdateMemberCertificateOptions_RequestSyntax"></a>

```
{
   "CertificateArn": "{{string}}",
   "Options": {
      "Export": "{{string}}",
      "ValidationMethod": "{{string}}"
   }
}
```

## Request Parameters
<a name="API_UpdateMemberCertificateOptions_RequestParameters"></a>

For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

The request accepts the following data in JSON format.

**Note**
In the following list, the required parameters are described first.

 ** [CertificateArn](#API_UpdateMemberCertificateOptions_RequestSyntax) **   <a name="ACM-UpdateMemberCertificateOptions-request-CertificateArn"></a>
The ARN of the certificate to update.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 2048.
Pattern: `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*`
Required: Yes

 ** [Options](#API_UpdateMemberCertificateOptions_RequestSyntax) **   <a name="ACM-UpdateMemberCertificateOptions-request-Options"></a>
The options to set. Set at least one. An option you omit is not sent to ACM, so it is unchanged.
Type: [AcmCertificateOptions](API_AcmCertificateOptions.md) object
Required: Yes

## Response Elements
<a name="API_UpdateMemberCertificateOptions_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response with an empty HTTP body.

## Errors
<a name="API_UpdateMemberCertificateOptions_Errors"></a>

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
<a name="API_UpdateMemberCertificateOptions_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/acm-2015-12-08/UpdateMemberCertificateOptions)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/acm-2015-12-08/UpdateMemberCertificateOptions)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/acm-2015-12-08/UpdateMemberCertificateOptions)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/acm-2015-12-08/UpdateMemberCertificateOptions)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/acm-2015-12-08/UpdateMemberCertificateOptions)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/acm-2015-12-08/UpdateMemberCertificateOptions)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/acm-2015-12-08/UpdateMemberCertificateOptions)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/acm-2015-12-08/UpdateMemberCertificateOptions)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/acm-2015-12-08/UpdateMemberCertificateOptions)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/acm-2015-12-08/UpdateMemberCertificateOptions)
