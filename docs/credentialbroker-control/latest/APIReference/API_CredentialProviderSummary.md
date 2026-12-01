---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_CredentialProviderSummary.html
---

# CredentialProviderSummary

Summary of a credential provider as returned by ListCredentialProviders. Omits the provider's type-specific configuration; call GetCredentialProvider for a single provider's full detail.

## Contents
<a name="API_CredentialProviderSummary_Contents"></a>

 ** credentialProviderArn **   <a name="credentialbrokercontrol-Type-CredentialProviderSummary-credentialProviderArn"></a>
Amazon Resource Name of a credential provider. Service-generated and stable for the life of the provider. The ARN embeds the parent pool, so it identifies the provider on its own without a separate pool identifier. Use it in IAM policies and anywhere an operation accepts a credential provider identifier.
Type: String
Pattern: `arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}`
Required: Yes

 ** credentialProviderId **   <a name="credentialbrokercontrol-Type-CredentialProviderSummary-credentialProviderId"></a>
Service-generated identifier of a credential provider. Opaque and stable for the life of the provider, and unique within its parent pool. Accepted anywhere an operation takes a provider identifier, in place of the provider's ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: Yes

 ** credentialProviderPoolId **   <a name="credentialbrokercontrol-Type-CredentialProviderSummary-credentialProviderPoolId"></a>
Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: Yes

 ** name **   <a name="credentialbrokercontrol-Type-CredentialProviderSummary-name"></a>
The name of a credential provider. Must be unique among the providers that currently exist in the same pool, and can be changed after creation with UpdateCredentialProvider. A deleted provider's name becomes available for reuse.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]{1,128}`
Required: Yes

 ** providerType **   <a name="credentialbrokercontrol-Type-CredentialProviderSummary-providerType"></a>
The kind of credential a provider obtains and the configuration it requires. Fixed when the provider is created and cannot be changed by a later update. New values may be added over time.
Type: String
Valid Values: `OAUTH | API_KEY`
Required: Yes

 ** status **   <a name="credentialbrokercontrol-Type-CredentialProviderSummary-status"></a>
Lifecycle status of a credential provider. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the provider reaches `READY` or `FAILED` on its own. Poll `GetCredentialProvider` to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error.
Type: String
Valid Values: `CREATING | UPDATING | DELETING | READY | FAILED`
Required: Yes

 ** createdAt **   <a name="credentialbrokercontrol-Type-CredentialProviderSummary-createdAt"></a>
When the credential provider was created.
Type: Timestamp
Required: No

 ** statusReason **   <a name="credentialbrokercontrol-Type-CredentialProviderSummary-statusReason"></a>
Explains why a resource is in a non-terminal status (e.g., FAILED, DELETING).
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Required: No

 ** updatedAt **   <a name="credentialbrokercontrol-Type-CredentialProviderSummary-updatedAt"></a>
When the credential provider was last modified. Equal to `createdAt` until the first successful update.
Type: Timestamp
Required: No

## See Also
<a name="API_CredentialProviderSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/CredentialProviderSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/CredentialProviderSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/CredentialProviderSummary)
