---
source_url: https://docs.aws.amazon.com/credentialbroker-control/latest/APIReference/API_CredentialProviderPoolSummary.html
---

# CredentialProviderPoolSummary

Summary of a credential provider pool as returned by ListCredentialProviderPools. Omits the pool's encryption and IAM Identity Center configuration; call GetCredentialProviderPool for a single pool's full detail.

## Contents
<a name="API_CredentialProviderPoolSummary_Contents"></a>

 ** credentialProviderPoolArn **   <a name="credentialbrokercontrol-Type-CredentialProviderPoolSummary-credentialProviderPoolArn"></a>
Amazon Resource Name of a credential provider pool. Service-generated and stable for the life of the pool. Use it in IAM policies and anywhere an operation accepts a pool identifier.
Type: String
Pattern: `arn:(aws|aws-us-gov|aws-cn|aws-iso|aws-iso-b|aws-iso-e|aws-iso-f|aws-eusc):credentialbroker:[a-z0-9-]{1,64}:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}`
Required: Yes

 ** credentialProviderPoolId **   <a name="credentialbrokercontrol-Type-CredentialProviderPoolSummary-credentialProviderPoolId"></a>
Service-generated identifier of a credential provider pool. Opaque and stable for the life of the pool. Accepted anywhere an operation takes a pool identifier, in place of the pool's ARN.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[a-z0-9]{1,64}`
Required: Yes

 ** name **   <a name="credentialbrokercontrol-Type-CredentialProviderPoolSummary-name"></a>
The name of a credential provider pool. Must be unique among the pools that currently exist in your account, and can be changed after creation with UpdateCredentialProviderPool. A deleted pool's name becomes available for reuse.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[a-zA-Z0-9_.-]{1,128}`
Required: Yes

 ** status **   <a name="credentialbrokercontrol-Type-CredentialProviderPoolSummary-status"></a>
Lifecycle status of a resource. Create, update, and delete are asynchronous: the operation returns immediately with a transitional status, and the resource reaches `READY` or `FAILED` on its own. Poll with the matching `Get` operation to observe the transition. New values may be added over time, so treat an unrecognized value as "still settling" rather than an error.
Type: String
Valid Values: `CREATING | UPDATING | DELETING | READY | FAILED`
Required: Yes

 ** createdAt **   <a name="credentialbrokercontrol-Type-CredentialProviderPoolSummary-createdAt"></a>
When the pool was created.
Type: Timestamp
Required: No

 ** updatedAt **   <a name="credentialbrokercontrol-Type-CredentialProviderPoolSummary-updatedAt"></a>
When the pool was last modified. Equal to `createdAt` until the first successful update.
Type: Timestamp
Required: No

## See Also
<a name="API_CredentialProviderPoolSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/credentialbroker-control-2026-09-30/CredentialProviderPoolSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/credentialbroker-control-2026-09-30/CredentialProviderPoolSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/credentialbroker-control-2026-09-30/CredentialProviderPoolSummary)
