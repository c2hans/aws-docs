---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_GetCredentialProviderPool.html
---

# GetCredentialProviderPool

Retrieves a CredentialProviderPool by identifier. The response does not include the pool's tags; call `ListTagsForResource` for those.

This is also the operation to poll while an asynchronous create, update, or delete settles: `status` reports the transition. Once a delete finishes the pool no longer exists, so this operation returns `ResourceNotFoundException` rather than a deleted status.

## Request Syntax
<a name="API_GetCredentialProviderPool_RequestSyntax"></a>

```
POST /GetCredentialProviderPool HTTP/1.1
Content-type: application/json

{
   "credentialProviderPoolIdentifier": "{{string}}"
}
```

## URI Request Parameters
<a name="API_GetCredentialProviderPool_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_GetCredentialProviderPool_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [credentialProviderPoolIdentifier](#API_GetCredentialProviderPool_RequestSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-request-credentialProviderPoolIdentifier"></a>
Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `(arn:aws(?:-cn|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}|[a-z0-9]{1,64})`
Required: Yes

## Response Syntax
<a name="API_GetCredentialProviderPool_ResponseSyntax"></a>

```
HTTP/1.1 200
Content-type: application/json

{
   "createdAt": number,
   "credentialProviderPoolArn": "string",
   "credentialProviderPoolId": "string",
   "encryptionConfiguration": { ... },
   "identityCenterApplicationArn": "string",
   "identityCenterConfiguration": {
      "idcInstanceArn": "string"
   },
   "name": "string",
   "status": "string",
   "statusReason": "string",
   "updatedAt": number
}
```

## Response Elements
<a name="API_GetCredentialProviderPool_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 200 response.

The following data is returned in JSON format by the service.

 ** [createdAt](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-createdAt"></a>
When the pool was created.
Type: Timestamp

 ** [credentialProviderPoolArn](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-credentialProviderPoolArn"></a>
Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier.
Type: String
Pattern: `arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}`

 ** [credentialProviderPoolId](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-credentialProviderPoolId"></a>
Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`

 ** [encryptionConfiguration](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-encryptionConfiguration"></a>
How cached tokens are encrypted at rest for the providers in this pool. Omit to encrypt with a service-owned key. Each provider in the pool uses this configuration unless it overrides it with a customer managed key of its own.
Type: [EncryptionConfiguration](API_EncryptionConfiguration.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [identityCenterApplicationArn](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-identityCenterApplicationArn"></a>
Amazon Resource Name of the IAM Identity Center application created for a pool. Service-generated and read-only. It is created when an Identity Center instance is associated with the pool and deleted when the association is removed. Because the application belongs to the pool, every credential provider in that pool reports the same value.
Type: String
Pattern: `arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):sso::[0-9]{12}:application/ssoins-[0-9a-f]{16}/apl-[0-9a-f]{16}`

 ** [identityCenterConfiguration](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-identityCenterConfiguration"></a>
Links a credential provider pool to an IAM Identity Center instance, so that providers in the pool can issue credentials for the identity in the caller's Identity Center session. A pool can be associated with at most one instance. Associating an instance creates an Identity Center application that the pool owns; every provider in the pool reports that same application.
Type: [IdentityCenterConfiguration](API_IdentityCenterConfiguration.md) object

 ** [name](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-name"></a>
The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]{1,128}`

 ** [status](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-status"></a>
Lifecycle status of a resource. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the resource reaches `READY` or `FAILED` on its own. Poll with the matching `Get` operation to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error.
Type: String
Valid Values: `CREATING | UPDATING | DELETING | READY | FAILED`

 ** [statusReason](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-statusReason"></a>
Present when status = FAILED.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.

 ** [updatedAt](#API_GetCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-GetCredentialProviderPool-response-updatedAt"></a>
When the pool was last modified. Equal to `createdAt` until the first successful update.
Type: Timestamp

## Errors
<a name="API_GetCredentialProviderPool_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform the request, or a resource the request depends on refused access. `reason` distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.
HTTP Status Code: 403

 ** InternalServerException **
The request failed because of an unexpected error in the service. Whether the request took effect is undefined, so for a create or update, read the resource back before retrying. Retryable: the same request may succeed later.
 ** retryAfterSeconds **
The number of seconds to wait before retrying. If this field is absent, retry with exponential backoff.
HTTP Status Code: 500

 ** ResourceNotFoundException **
The requested resource does not exist, or the caller is not permitted to know that it exists. A resource that was deleted, or that is still being created, can also be reported this way.
 ** resourceId **
The identifier of the resource that could not be found, echoed from the request.
 ** resourceType **
The type of the resource named by `resourceId`, when present.
HTTP Status Code: 404

 ** ThrottlingException **
The request was denied because the caller exceeded a request rate limit. Nothing was changed. Retry with exponential backoff, honoring `retryAfterSeconds` when it is present.
 ** retryAfterSeconds **
The number of seconds to wait before retrying. If this field is absent, retry with exponential backoff.
HTTP Status Code: 429

 ** ValidationException **
The request is not valid. The request was rejected before any change was made, so it is safe to correct the input and retry. Use `reason` to branch in code and `message` for the human-readable detail of which field or combination of fields was at fault.
HTTP Status Code: 400

## See Also
<a name="API_GetCredentialProviderPool_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/GetCredentialProviderPool)
