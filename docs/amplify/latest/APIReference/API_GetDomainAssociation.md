---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_GetDomainAssociation.html
---

# GetDomainAssociation

Retrieves a domain association for an Amplify Gen 3 app.

## Request Syntax
<a name="API_GetDomainAssociation_RequestSyntax"></a>

```
GET /apps/{{AppName}}/domains/{{DomainName}} HTTP/1.1
```

## URI Request Parameters
<a name="API_GetDomainAssociation_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_GetDomainAssociation_RequestSyntax) **   <a name="amplifygen3-GetDomainAssociation-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

 ** [DomainName](#API_GetDomainAssociation_RequestSyntax) **   <a name="amplifygen3-GetDomainAssociation-request-uri-DomainName"></a>
The fully qualified domain name.
Length Constraints: Minimum length of 4. Maximum length of 64.
Pattern: `([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}`
Required: Yes

## Request Body
<a name="API_GetDomainAssociation_RequestBody"></a>

The request does not have a request body.

## Response Syntax
<a name="API_GetDomainAssociation_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "AppName": "string",
   "CertificateStatus": "string",
   "CreatedAt": number,
   "DnsManagementType": "string",
   "DnsRecords": [
      {
         "Name": "string",
         "Purpose": "string",
         "Type": "string",
         "Value": "string"
      }
   ],
   "DomainAssociationArn": "string",
   "DomainName": "string",
   "DomainStatus": "string",
   "OwnershipVerificationStatus": "string",
   "Routing": { ... },
   "StatusMessage": "string",
   "StatusReasonCode": "string",
   "UpdatedAt": number
}
```

## Response Elements
<a name="API_GetDomainAssociation_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [AppName](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-AppName"></a>
The name of the app.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 40.

 ** [CertificateStatus](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-CertificateStatus"></a>
The status of the domain's TLS certificate.
Type: String
Valid Values: `PENDING_VERIFICATION | ISSUED | FAILED`

 ** [CreatedAt](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-CreatedAt"></a>
The time at which the domain association was created. The value is in ISO-8601 format.
Type: Timestamp

 ** [DnsManagementType](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-DnsManagementType"></a>
The DNS management option that you chose for the domain. Valid values:
+ ROUTE\_53: Amplify Gen 3 creates the records in an Amazon Route 53 hosted zone in your account.
+ MANUAL: You create the records with your DNS provider.
+ NS\_DELEGATION: Amplify Gen 3 creates a hosted zone, and you delegate the domain to its name servers.
Type: String
Valid Values: `ROUTE_53 | MANUAL | NS_DELEGATION`

 ** [DnsRecords](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-DnsRecords"></a>
The DNS records that must be configured for the domain.
Type: Array of [DnsRecord](API_DnsRecord.md) objects

 ** [DomainAssociationArn](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-DomainAssociationArn"></a>
The Amazon Resource Name (ARN) of the domain association.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

 ** [DomainName](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-DomainName"></a>
The fully qualified domain name.
Type: String
Length Constraints: Minimum length of 4. Maximum length of 64.
Pattern: `([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}`

 ** [DomainStatus](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-DomainStatus"></a>
The status of the domain association.
Type: String
Valid Values: `CREATING | PENDING_CERTIFICATE_VALIDATION | PENDING_OWNERSHIP_VALIDATION | PENDING_DNS_VALIDATION | PENDING_NS_DELEGATION | PROVISIONING | ACTIVE | UPDATING | DELETING | CREATE_FAILED | UPDATE_FAILED | DELETE_FAILED`

 ** [OwnershipVerificationStatus](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-OwnershipVerificationStatus"></a>
The status of domain ownership verification.
Type: String
Valid Values: `PENDING_VERIFICATION | VERIFIED | FAILED`

 ** [Routing](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-Routing"></a>
The routing configuration for the domain.
Type: [Routing](API_Routing.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [StatusMessage](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-StatusMessage"></a>
A message describing the status.
Type: String

 ** [StatusReasonCode](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-StatusReasonCode"></a>
A code that identifies the reason for the status.
Type: String
Valid Values: `CERTIFICATE_VALIDATION_TIMEOUT | DNS_VALIDATION_TIMEOUT | OWNERSHIP_VALIDATION_TIMEOUT | NS_DELEGATION_TIMEOUT | CAA_RECORD_BLOCKED | ALIAS_NOT_FOUND | CLOUDFRONT_LIMIT_EXCEEDED | CERTIFICATE_ISSUANCE_FAILED | CLOUDFRONT_CONFIGURATION_FAILED | CLOUDFRONT_UPDATE_FAILED | CLOUDFRONT_CLEANUP_FAILED | INTERNAL_ERROR`

 ** [UpdatedAt](#API_GetDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-GetDomainAssociation-response-UpdatedAt"></a>
The time at which the domain association was last updated. The value is in ISO-8601 format.
Type: Timestamp

## Errors
<a name="API_GetDomainAssociation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** InternalServerException **
An internal error occurred. Retry the request.
 ** message **
A message that describes the error.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource was not found.
 ** message **
A message that describes the error.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because the request rate exceeds the allowed limit.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the service quota that caused the throttling.
 ** retryAfterSeconds **
The number of seconds to wait before you retry the request.
 ** serviceCode **
The code of the service that the quota belongs to.
HTTP Status Code: 429

 ** ValidationException **
The request contains invalid parameters or is otherwise malformed.
 ** message **
A message that describes the error.
HTTP Status Code: 400

## See Also
<a name="API_GetDomainAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/GetDomainAssociation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/GetDomainAssociation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/GetDomainAssociation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/GetDomainAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/GetDomainAssociation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/GetDomainAssociation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/GetDomainAssociation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/GetDomainAssociation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/GetDomainAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/GetDomainAssociation)
