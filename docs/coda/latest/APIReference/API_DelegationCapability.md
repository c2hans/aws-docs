---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_DelegationCapability.html
---

# DelegationCapability

The permissions that a delegation provisions for one capability.

## Contents
<a name="API_DelegationCapability_Contents"></a>

 ** CapabilityArn **   <a name="CODA-Type-DelegationCapability-CapabilityArn"></a>
The ARN of the capability.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):capability/[a-z0-9]{1,64}`
Required: Yes

 ** CapabilityName **   <a name="CODA-Type-DelegationCapability-CapabilityName"></a>
The name of the capability as it was when the delegation was created.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 128.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: No

 ** Description **   <a name="CODA-Type-DelegationCapability-Description"></a>
A description of the capability as it was when the delegation was created. It is returned only to the service provider that created the delegation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** GrantType **   <a name="CODA-Type-DelegationCapability-GrantType"></a>
The type of capability grant that the capability provisions.
Type: String
Valid Values: `DELEGATION_AND_ACCESS | DELEGATION_ONLY`
Required: No

 ** ManagedPolicyArns **   <a name="CODA-Type-DelegationCapability-ManagedPolicyArns"></a>
The ARNs of the AWS managed policies attached to the role.
Type: Array of strings
Array Members: Minimum number of 0 items. Maximum number of 20 items.
Length Constraints: Minimum length of 20. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:iam::aws:policy/([A-Za-z0-9.,+@=_-]+/)*[A-Za-z0-9.,+@=_-]+`
Required: No

 ** Parameters **   <a name="CODA-Type-DelegationCapability-Parameters"></a>
The parameter values supplied for the capability on the delegation.
Type: Array of [ParameterValue](API_ParameterValue.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

 ** PolicyDocument **   <a name="CODA-Type-DelegationCapability-PolicyDocument"></a>
The inline IAM policy template of the capability as it was when the delegation was created. Variables are not substituted.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 20480.
Pattern: `[\u0009\u000A\u000D\u0020-\u00FF]*`
Required: No

 ** RoleName **   <a name="CODA-Type-DelegationCapability-RoleName"></a>
The name of the IAM role provisioned in each linked account for the capability. This member is present only when the capability provisions an IAM role and a role name is set.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\w+=,.@-]+`
Required: No

## See Also
<a name="API_DelegationCapability_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/DelegationCapability)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/DelegationCapability)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/DelegationCapability)
