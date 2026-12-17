---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_UpdateTargetDomain.html
---

# UpdateTargetDomain

Updates a target domain record.

## Request Syntax
<a name="API_UpdateTargetDomain_RequestSyntax"></a>

```
PATCH /target-domains/{{targetDomainId}} HTTP/1.1
Content-type: application/json

{
   "verificationMethod": "{{string}}"
}
```

## URI Request Parameters
<a name="API_UpdateTargetDomain_RequestParameters"></a>

The request uses the following URI parameters.

 ** [targetDomainId](#API_UpdateTargetDomain_RequestSyntax) **   <a name="continuum-UpdateTargetDomain-request-uri-targetDomainId"></a>
Unique identifier of the created target domain.
Required: Yes

## Request Body
<a name="API_UpdateTargetDomain_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [verificationMethod](#API_UpdateTargetDomain_RequestSyntax) **   <a name="continuum-UpdateTargetDomain-request-verificationMethod"></a>
Verification method for the target domain.
Type: String
Valid Values: `DNS_TXT | HTTP_ROUTE | PRIVATE_VPC`
Required: Yes

## Response Syntax
<a name="API_UpdateTargetDomain_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "createdAt": "string",
   "domainName": "string",
   "targetDomainId": "string",
   "verificationDetails": {
      "dnsTxt": {
         "dnsRecordName": "string",
         "dnsRecordType": "string",
         "token": "string"
      },
      "httpRoute": {
         "routePath": "string",
         "token": "string"
      },
      "method": "string"
   },
   "verificationStatus": "string",
   "verificationStatusReason": "string",
   "verifiedAt": "string"
}
```

## Response Elements
<a name="API_UpdateTargetDomain_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [createdAt](#API_UpdateTargetDomain_ResponseSyntax) **   <a name="continuum-UpdateTargetDomain-response-createdAt"></a>
Timestamp when the target domain was registered.
Type: Timestamp

 ** [domainName](#API_UpdateTargetDomain_ResponseSyntax) **   <a name="continuum-UpdateTargetDomain-response-domainName"></a>
Name of the target domain.
Type: String

 ** [targetDomainId](#API_UpdateTargetDomain_ResponseSyntax) **   <a name="continuum-UpdateTargetDomain-response-targetDomainId"></a>
Unique identifier of the target domain.
Type: String

 ** [verificationDetails](#API_UpdateTargetDomain_ResponseSyntax) **   <a name="continuum-UpdateTargetDomain-response-verificationDetails"></a>
Verification details to verify registered target domain.
Type: [TargetDomainVerificationDetails](API_TargetDomainVerificationDetails.md) object

 ** [verificationStatus](#API_UpdateTargetDomain_ResponseSyntax) **   <a name="continuum-UpdateTargetDomain-response-verificationStatus"></a>
Current verification status of the registered target domain.
Type: String
Valid Values: `PENDING | VERIFIED | FAILED | UNREACHABLE`

 ** [verificationStatusReason](#API_UpdateTargetDomain_ResponseSyntax) **   <a name="continuum-UpdateTargetDomain-response-verificationStatusReason"></a>
Reason for the current target domain verification status.
Type: String

 ** [verifiedAt](#API_UpdateTargetDomain_ResponseSyntax) **   <a name="continuum-UpdateTargetDomain-response-verifiedAt"></a>
Timestamp when the target domain was last successfully verified.
Type: Timestamp

## Errors
<a name="API_UpdateTargetDomain_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You don't have permission to perform this action. Verify that your IAM policy includes the required permissions.
 ** message **
Error description.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource. Check the state of the resource and try again.
 ** message **
Error description.
HTTP Status Code: 409

 ** InternalServerException **
An unexpected error occurred on the server. Try the request again.
 ** message **
Error description.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The resource you requested doesn't exist. Check the identifier and try again.
 ** message **
Error description.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied due to request throttling.
 ** message **
Description of the throttling error.
HTTP Status Code: 429

 ** ValidationException **
The request isn't valid. Check the request parameters and try again.
 ** fieldList **
The fields that failed validation, if the failure is about specific fields.
 ** message **
Error description.
HTTP Status Code: 400

## See Also
<a name="API_UpdateTargetDomain_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/UpdateTargetDomain)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/UpdateTargetDomain)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/UpdateTargetDomain)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/UpdateTargetDomain)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/UpdateTargetDomain)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/UpdateTargetDomain)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/UpdateTargetDomain)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/UpdateTargetDomain)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/UpdateTargetDomain)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/UpdateTargetDomain)
