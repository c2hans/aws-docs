---
source_url: https://docs.aws.amazon.com/connect/latest/APIReference/API_connect-customer-profiles_CreateDomainReplicaDefinition.html
---

# CreateDomainReplicaDefinition

Creates a replica definition for a domain. The replica definition enables replication of the domain's Customer Profiles configuration to the specified replica Region.

This API is available only to Amazon Connect Global Resiliency customers. To onboard Customer Profiles to Amazon Connect Global Resiliency, contact AWS Support.

A domain can have only one replica definition. Replication is supported between US East (N. Virginia) and US West (Oregon), so the replica Region is the other Region of this pair. You can create a replica definition only for a domain that contains no profiles, and you cannot create one for a domain that was itself created by replication. After you create a replica definition, you cannot change its `KmsKey`.

If the domain is associated with an Amazon Connect instance, it must be an Amazon Connect Customer instance, and the caller must have permission to call `connect:DescribeInstanceAttribute` on it.

## Request Syntax
<a name="API_connect-customer-profiles_CreateDomainReplicaDefinition_RequestSyntax"></a>

```
POST /domains/{{DomainName}}/replica-definitions HTTP/1.1
Content-type: application/json

{
   "DeadLetterQueueUrl": "{{string}}",
   "KmsKey": "{{string}}",
   "Region": "{{string}}"
}
```

## URI Request Parameters
<a name="API_connect-customer-profiles_CreateDomainReplicaDefinition_RequestParameters"></a>

The request uses the following URI parameters.

 ** [DomainName](#API_connect-customer-profiles_CreateDomainReplicaDefinition_RequestSyntax) **   <a name="connect-connect-customer-profiles_CreateDomainReplicaDefinition-request-uri-DomainName"></a>
The unique name of the domain.
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `^[a-zA-Z0-9_-]+$`
Required: Yes

## Request Body
<a name="API_connect-customer-profiles_CreateDomainReplicaDefinition_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [DeadLetterQueueUrl](#API_connect-customer-profiles_CreateDomainReplicaDefinition_RequestSyntax) **   <a name="connect-connect-customer-profiles_CreateDomainReplicaDefinition-request-DeadLetterQueueUrl"></a>
The URL of the SQS dead letter queue in the replica Region, which is used for reporting errors associated with ingesting data from third party applications.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

 ** [KmsKey](#API_connect-customer-profiles_CreateDomainReplicaDefinition_RequestSyntax) **   <a name="connect-connect-customer-profiles_CreateDomainReplicaDefinition-request-KmsKey"></a>
The customer managed AWS Key Management Service key ARN in the replica Region. Customer Profiles uses this key to encrypt the domain's data in the replica Region. You cannot change this value after the replica definition is created.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: Yes

 ** [Region](#API_connect-customer-profiles_CreateDomainReplicaDefinition_RequestSyntax) **   <a name="connect-connect-customer-profiles_CreateDomainReplicaDefinition-request-Region"></a>
The Region to replicate the domain to. If you call this API in US East (N. Virginia), this must be US West (Oregon), and the other way around.
Type: String
Length Constraints: Minimum length of 8. Maximum length of 31.
Pattern: `^[a-z]{2,4}(-[a-z]+){1,3}(-[0-9]+)?$`
Required: Yes

## Response Syntax
<a name="API_connect-customer-profiles_CreateDomainReplicaDefinition_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "DomainReplicaDefinition": {
      "CreatedAt": number,
      "DeadLetterQueueUrl": "string",
      "KmsKey": "string",
      "LastUpdatedAt": number,
      "Region": "string"
   }
}
```

## Response Elements
<a name="API_connect-customer-profiles_CreateDomainReplicaDefinition_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [DomainReplicaDefinition](#API_connect-customer-profiles_CreateDomainReplicaDefinition_ResponseSyntax) **   <a name="connect-connect-customer-profiles_CreateDomainReplicaDefinition-response-DomainReplicaDefinition"></a>
The replica definition that was created.
Type: [DomainReplicaDefinition](API_connect-customer-profiles_DomainReplicaDefinition.md) object

## Errors
<a name="API_connect-customer-profiles_CreateDomainReplicaDefinition_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
You do not have sufficient access to perform this action.
HTTP Status Code: 403

 ** BadRequestException **
The input you provided is invalid.
HTTP Status Code: 400

 ** ConflictException **
The request conflicts with the current state of the resource.
 ** ResourceId **
The identifier of the resource that caused the conflict, if available.
 ** ResourceType **
The type of the resource that caused the conflict, if available.
HTTP Status Code: 409

 ** InternalServerException **
An internal service error occurred.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource does not exist, or access was denied.
HTTP Status Code: 404

 ** ThrottlingException **
You exceeded the maximum number of requests.
HTTP Status Code: 429

## See Also
<a name="API_connect-customer-profiles_CreateDomainReplicaDefinition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/customer-profiles-2020-08-15/CreateDomainReplicaDefinition)
