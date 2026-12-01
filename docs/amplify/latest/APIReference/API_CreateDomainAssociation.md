---
source_url: https://docs.aws.amazon.com/amplify/latest/APIReference/API_CreateDomainAssociation.html
---

# CreateDomainAssociation

Creates a domain association that connects a custom domain to an Amplify Gen 3 app.

## Request Syntax
<a name="API_CreateDomainAssociation_RequestSyntax"></a>

```
POST /apps/{{AppName}}/domains HTTP/1.1
Content-type: application/json

{
   "DnsManagementType": "{{string}}",
   "DomainName": "{{string}}",
   "Routing": { ... },
   "Tags": {
      "{{string}}" : "{{string}}"
   }
}
```

## URI Request Parameters
<a name="API_CreateDomainAssociation_RequestParameters"></a>

The request uses the following URI parameters.

 ** [AppName](#API_CreateDomainAssociation_RequestSyntax) **   <a name="amplifygen3-CreateDomainAssociation-request-uri-AppName"></a>
The name of the app.
Length Constraints: Minimum length of 1. Maximum length of 40.
Required: Yes

## Request Body
<a name="API_CreateDomainAssociation_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [DnsManagementType](#API_CreateDomainAssociation_RequestSyntax) **   <a name="amplifygen3-CreateDomainAssociation-request-DnsManagementType"></a>
Specifies who manages the DNS records for the domain. Valid values:
+ ROUTE\_53: Amplify Gen 3 creates the records in an Amazon Route 53 hosted zone in your account.
+ MANUAL: You create the records with your DNS provider.
+ NS\_DELEGATION: Amplify Gen 3 creates a hosted zone, and you delegate the domain to its name servers.
Type: String
Valid Values: `ROUTE_53 | MANUAL | NS_DELEGATION`
Required: Yes

 ** [DomainName](#API_CreateDomainAssociation_RequestSyntax) **   <a name="amplifygen3-CreateDomainAssociation-request-DomainName"></a>
The fully qualified domain name.
Type: String
Length Constraints: Minimum length of 4. Maximum length of 64.
Pattern: `([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}`
Required: Yes

 ** [Routing](#API_CreateDomainAssociation_RequestSyntax) **   <a name="amplifygen3-CreateDomainAssociation-request-Routing"></a>
The routing configuration for the domain.
Type: [Routing](API_Routing.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** [Tags](#API_CreateDomainAssociation_RequestSyntax) **   <a name="amplifygen3-CreateDomainAssociation-request-Tags"></a>
The tags to apply to the resource.
Type: String to string map
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `[a-zA-Z0-9 _\.:\/=+\-@]+`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `[a-zA-Z0-9 _\.:\/=+\-@]*`
Required: No

## Response Syntax
<a name="API_CreateDomainAssociation_ResponseSyntax"></a>

```
HTTP/1.1 201
Content-type: application/json

{
   "DnsRecords": [
      {
         "Name": "string",
         "Purpose": "string",
         "Type": "string",
         "Value": "string"
      }
   ],
   "DomainAssociationArn": "string",
   "DomainStatus": "string"
}
```

## Response Elements
<a name="API_CreateDomainAssociation_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 201 response.

The following data is returned in JSON format by the service.

 ** [DnsRecords](#API_CreateDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-CreateDomainAssociation-response-DnsRecords"></a>
The DNS records that must be configured for the domain.
Type: Array of [DnsRecord](API_DnsRecord.md) objects

 ** [DomainAssociationArn](#API_CreateDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-CreateDomainAssociation-response-DomainAssociationArn"></a>
The Amazon Resource Name (ARN) of the domain association.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.

 ** [DomainStatus](#API_CreateDomainAssociation_ResponseSyntax) **   <a name="amplifygen3-CreateDomainAssociation-response-DomainStatus"></a>
The status of the domain association.
Type: String
Valid Values: `CREATING | PENDING_CERTIFICATE_VALIDATION | PENDING_OWNERSHIP_VALIDATION | PENDING_DNS_VALIDATION | PENDING_NS_DELEGATION | PROVISIONING | ACTIVE | UPDATING | DELETING | CREATE_FAILED | UPDATE_FAILED | DELETE_FAILED`

## Errors
<a name="API_CreateDomainAssociation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient permissions to perform this action.
 ** message **
A message that describes the error.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource.
 ** message **
A message that describes the error.
HTTP Status Code: 409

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

 ** ServiceQuotaExceededException **
The request would exceed a service quota for your account.
 ** message **
A message that describes the error.
 ** quotaCode **
The code of the service quota that was exceeded.
 ** serviceCode **
The code of the service that the quota belongs to.
HTTP Status Code: 402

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
<a name="API_CreateDomainAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/amplifygen3-2025-09-18/CreateDomainAssociation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/amplifygen3-2025-09-18/CreateDomainAssociation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/amplifygen3-2025-09-18/CreateDomainAssociation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/amplifygen3-2025-09-18/CreateDomainAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/amplifygen3-2025-09-18/CreateDomainAssociation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/amplifygen3-2025-09-18/CreateDomainAssociation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/amplifygen3-2025-09-18/CreateDomainAssociation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/amplifygen3-2025-09-18/CreateDomainAssociation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/amplifygen3-2025-09-18/CreateDomainAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/amplifygen3-2025-09-18/CreateDomainAssociation)
