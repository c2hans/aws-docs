---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_DeleteCredentialProviderPool.html
---

# DeleteCredentialProviderPool

Deletes a CredentialProviderPool. Deletion is asynchronous; the pool transitions to DELETING.

The operation is idempotent. Poll `GetCredentialProviderPool` until it returns a resource-not-found error to observe that deletion has finished.

 **Required permissions:** in addition to permission for this operation, the service performs `sso:DeleteApplication` on your behalf, but only when the pool is associated with an IAM Identity Center instance.

## Request Syntax
<a name="API_DeleteCredentialProviderPool_RequestSyntax"></a>

```
POST /DeleteCredentialProviderPool HTTP/1.1
Content-type: application/json

{
   "credentialProviderPoolIdentifier": "{{string}}"
}
```

## URI Request Parameters
<a name="API_DeleteCredentialProviderPool_RequestParameters"></a>

The request does not use any URI parameters.

## Request Body
<a name="API_DeleteCredentialProviderPool_RequestBody"></a>

The request accepts the following data in JSON format.

 ** [credentialProviderPoolIdentifier](#API_DeleteCredentialProviderPool_RequestSyntax) **   <a name="credentialbrokercontrol-DeleteCredentialProviderPool-request-credentialProviderPoolIdentifier"></a>
Identifies a credential provider pool. Accepts either the pool's ARN or its service-generated ID; both refer to the same pool.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 256.
Pattern: `(arn:aws(?:-cn|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}|[a-z0-9]{1,64})`
Required: Yes

## Response Syntax
<a name="API_DeleteCredentialProviderPool_ResponseSyntax"></a>

```
HTTP/1.1 202
Content-type: application/json

{
   "credentialProviderPoolArn": "string",
   "credentialProviderPoolId": "string",
   "status": "string"
}
```

## Response Elements
<a name="API_DeleteCredentialProviderPool_ResponseElements"></a>

If the action is successful, the service sends back an HTTP 202 response.

The following data is returned in JSON format by the service.

 ** [credentialProviderPoolArn](#API_DeleteCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-DeleteCredentialProviderPool-response-credentialProviderPoolArn"></a>
Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier.
Type: String
Pattern: `arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}`

 ** [credentialProviderPoolId](#API_DeleteCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-DeleteCredentialProviderPool-response-credentialProviderPoolId"></a>
Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`

 ** [status](#API_DeleteCredentialProviderPool_ResponseSyntax) **   <a name="credentialbrokercontrol-DeleteCredentialProviderPool-response-status"></a>
Delete is asynchronous; the pool transitions to DELETING.
Type: String
Valid Values: `CREATING | UPDATING | DELETING | READY | FAILED`

## Errors
<a name="API_DeleteCredentialProviderPool_Errors"></a>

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
<a name="API_DeleteCredentialProviderPool_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/DeleteCredentialProviderPool)
