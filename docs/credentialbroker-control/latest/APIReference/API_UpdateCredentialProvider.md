---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_UpdateCredentialProvider.html
---

# UpdateCredentialProvider

Updates a CredentialProvider asynchronously. Supply only the fields to change; omitted fields are left unchanged (partial update). The configuration member you set must match the provider's existing type — an update cannot change the provider type.

The operation is idempotent. It returns the provider with a transitional `status`; poll `GetCredentialProvider` to observe the transition.

 **Required permissions:** in addition to permission for this operation, the service performs these actions on your behalf, each only when the request calls for it: `secretsmanager:GetSecretValue` and `secretsmanager:DescribeSecret` when the provider references a secret you own; `secretsmanager:CreateSecret` and `secretsmanager:PutSecretValue` when you supply the credential value instead, so that the service stores it in a secret it creates or updates; `secretsmanager:DeleteSecret` when an update leaves a service-created secret no longer needed; and `kms:CreateGrant`, `kms:DescribeKey`, `kms:GenerateDataKeyWithoutPlaintext`, `kms:ReEncryptFrom`, `kms:ReEncryptTo`, `kms:Encrypt`, and `kms:Decrypt` when a customer managed KMS key is in use.

## Request Syntax
<a name="API_UpdateCredentialProvider_RequestSyntax"></a>

```
POST /UpdateCredentialProvider HTTP/1.1
Content-type: application/json

{
   "credentialProviderIdentifier": "{{string}}",
   "credentialProviderPoolIdentifier": "{{string}}",
   "name": "{{string}}",
   "providerConfigurationInput": { ... }
}
```

## URI Request Parameters
<a name="API_UpdateCredentialProvider_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_UpdateCredentialProvider_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [credentialProviderIdentifier](#API_UpdateCredentialProvider_RequestSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-request-credentialProviderIdentifier"></a>
Identifies a credential provider. Accepts either the provider's ARN or its service-generated ID; both refer to the same provider.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `(arn:aws(?:-cn|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}|[a-z0-9]{1,64})`
Required: Yes

 ** [credentialProviderPoolIdentifier](#API_UpdateCredentialProvider_RequestSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-request-credentialProviderPoolIdentifier"></a>
Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `(arn:aws(?:-cn|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}|[a-z0-9]{1,64})`
Required: Yes

 ** [name](#API_UpdateCredentialProvider_RequestSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-request-name"></a>
Rename the provider. If provided, MUST be unique within the pool; omitting leaves the name unchanged.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]{1,128}`
Required: No

 ** [providerConfigurationInput](#API_UpdateCredentialProvider_RequestSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-request-providerConfigurationInput"></a>
Type-specific fields to update. Omit to change only the name; within that member, omit any field to leave it unchanged. The member must match the provider's existing type.
Type: [CredentialProviderConfigurationInput](API_CredentialProviderConfigurationInput.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: No

## Response Syntax
<a name="API_UpdateCredentialProvider_ResponseSyntax"></a>

```
HTTP/1.1 202
Content-type: application/json

{
   "createdAt": number,
   "credentialProviderArn": "string",
   "credentialProviderId": "string",
   "credentialProviderPoolId": "string",
   "name": "string",
   "providerConfiguration": { ... },
   "providerType": "string",
   "status": "string",
   "statusReason": "string",
   "updatedAt": number
}
```

## Response Elements
<a name="API_UpdateCredentialProvider_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response.

The following data is returned in JSON format by the service.

 ** [createdAt](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-createdAt"></a>
When the credential provider was created.
Type: Timestamp

 ** [credentialProviderArn](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-credentialProviderArn"></a>
Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier.
Type: String
Pattern: `arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}`

 ** [credentialProviderId](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-credentialProviderId"></a>
Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`

 ** [credentialProviderPoolId](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-credentialProviderPoolId"></a>
Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`

 ** [name](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-name"></a>
The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]{1,128}`

 ** [providerConfiguration](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-providerConfiguration"></a>
Type-specific output configuration. The member that is set matches the provider type.
Type: [CredentialProviderConfigurationOutput](API_CredentialProviderConfigurationOutput.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.

 ** [providerType](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-providerType"></a>
The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time.
Type: String
Valid Values: `OAUTH | API_KEY`

 ** [status](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-status"></a>
Lifecycle status of a credential provider. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the provider reaches `READY` or `FAILED` on its own. Poll `GetCredentialProvider` to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error.
Type: String
Valid Values: `CREATING | UPDATING | DELETING | READY | FAILED`

 ** [statusReason](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-statusReason"></a>
Explains why a resource is in a non-terminal status (e.g., FAILED, DELETING).
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.

 ** [updatedAt](#API_UpdateCredentialProvider_ResponseSyntax) **   <a name="credentialbrokercontrol-UpdateCredentialProvider-response-updatedAt"></a>
When the credential provider was last modified. Equal to `createdAt` until the first successful update.
Type: Timestamp

## Errors
<a name="API_UpdateCredentialProvider_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** AccessDeniedException **
The caller is not authorized to perform the request, or a resource the request depends on refused access. `reason` distinguishes a denial by this service from a denial reported by a dependency the caller configured, such as a customer-owned secret, KMS key, or external identity provider, which usually points at a permission or configuration fix outside this API.
HTTP Status Code: 403

 ** ConflictException **
The request conflicts with the current state of the resource. Nothing was changed. Depending on `reason`, the request may succeed if retried once the resource reaches a settled state, or it may require different input (for example a name that is not already taken).
 ** resourceId **
The identifier of the resource the request conflicted with, when the service attributes the conflict to a single resource.
 ** resourceType **
The type of the resource named by `resourceId`, when present.
HTTP Status Code: 409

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
<a name="API_UpdateCredentialProvider_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/UpdateCredentialProvider)
