---
source_url: https://docs.aws.amazon.com/continuum/latest/APIReference/API_CreateTargetDomain.html
---

# CreateTargetDomain

Creates a target domain.

## Request Syntax
<a name="API_CreateTargetDomain_RequestSyntax"></a>

```
POST /target-domains HTTP/1.1
Content-type: application/json

{
   "tags": {
      "{{string}}" : "{{string}}"
   },
   "targetDomainName": "{{string}}",
   "verificationMethod": "{{string}}"
}
```

## URI Request Parameters
<a name="API_CreateTargetDomain_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_CreateTargetDomain_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [tags](#API_CreateTargetDomain_RequestSyntax) **   <a name="continuum-CreateTargetDomain-request-tags"></a>
Tags to add to the target domain when it's created.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 53 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Required: No

 ** [targetDomainName](#API_CreateTargetDomain_RequestSyntax) **   <a name="continuum-CreateTargetDomain-request-targetDomainName"></a>
Domain name of the target domain.
Type: String
Required: Yes

 ** [verificationMethod](#API_CreateTargetDomain_RequestSyntax) **   <a name="continuum-CreateTargetDomain-request-verificationMethod"></a>
Verification method for the target domain.
Type: String
Valid Values: `DNS_TXT | HTTP_ROUTE | PRIVATE_VPC`
Required: Yes

## Response Syntax
<a name="API_CreateTargetDomain_ResponseSyntax"></a>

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
<a name="API_CreateTargetDomain_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [createdAt](#API_CreateTargetDomain_ResponseSyntax) **   <a name="continuum-CreateTargetDomain-response-createdAt"></a>
Timestamp when the target domain was registered.
Type: Timestamp

 ** [domainName](#API_CreateTargetDomain_ResponseSyntax) **   <a name="continuum-CreateTargetDomain-response-domainName"></a>
Name of the created target domain.
Type: String

 ** [targetDomainId](#API_CreateTargetDomain_ResponseSyntax) **   <a name="continuum-CreateTargetDomain-response-targetDomainId"></a>
Unique identifier of the created target domain.
Type: String

 ** [verificationDetails](#API_CreateTargetDomain_ResponseSyntax) **   <a name="continuum-CreateTargetDomain-response-verificationDetails"></a>
Verification details to verify registered target domain.
Type: [TargetDomainVerificationDetails](API_TargetDomainVerificationDetails.md) object

 ** [verificationStatus](#API_CreateTargetDomain_ResponseSyntax) **   <a name="continuum-CreateTargetDomain-response-verificationStatus"></a>
Current verification status of the registered target domain.
Type: String
Valid Values: `PENDING | VERIFIED | FAILED | UNREACHABLE`

 ** [verificationStatusReason](#API_CreateTargetDomain_ResponseSyntax) **   <a name="continuum-CreateTargetDomain-response-verificationStatusReason"></a>
Reason for the current target domain verification status.
Type: String

 ** [verifiedAt](#API_CreateTargetDomain_ResponseSyntax) **   <a name="continuum-CreateTargetDomain-response-verifiedAt"></a>
Timestamp when the target domain was last successfully verified.
Type: Timestamp

## Errors
<a name="API_CreateTargetDomain_Errors"></a>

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

 ** ServiceQuotaExceededException **
The request would exceed a service quota. Request a quota increase or reduce your usage, then try again.
 ** message **
Error description.
 ** quotaCode **
Code identifying the quota that would be exceeded.
 ** serviceCode **
Code identifying the service that owns the quota.
HTTP Status Code: 402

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
<a name="API_CreateTargetDomain_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/continuum-2022-07-26/CreateTargetDomain)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/continuum-2022-07-26/CreateTargetDomain)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/continuum-2022-07-26/CreateTargetDomain)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/continuum-2022-07-26/CreateTargetDomain)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/continuum-2022-07-26/CreateTargetDomain)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/continuum-2022-07-26/CreateTargetDomain)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/continuum-2022-07-26/CreateTargetDomain)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/continuum-2022-07-26/CreateTargetDomain)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/continuum-2022-07-26/CreateTargetDomain)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/continuum-2022-07-26/CreateTargetDomain)
