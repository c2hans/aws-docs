---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_DelegationCapabilityParameter.html
---

# DelegationCapabilityParameter

Per-capability inputs for one capability in a delegation: parameter values and an IAM role name. On AcceptDelegation, an entry must set a member other than `CapabilityArn`. On CreateDelegation, an entry that sets no other member has no effect.

## Contents
<a name="API_DelegationCapabilityParameter_Contents"></a>

 ** CapabilityArn **   <a name="CODA-Type-DelegationCapabilityParameter-CapabilityArn"></a>
The ARN of the capability that the entry applies to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):capability/[a-z0-9]{1,64}`
Required: Yes

 ** Parameters **   <a name="CODA-Type-DelegationCapabilityParameter-Parameters"></a>
Values for the capability's parameters, each naming one of its parameter definitions. You can set this member only on CreateDelegation, and the values cannot be changed after creation.
Type: Array of [ParameterValue](API_ParameterValue.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

 ** RoleName **   <a name="CODA-Type-DelegationCapabilityParameter-RoleName"></a>
The name of the IAM role to provision in linked accounts for the capability. On CreateDelegation, the name replaces the capability's `DefaultRoleName`. On AcceptDelegation, it replaces the name set on CreateDelegation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Pattern: `[\w+=,.@-]+`
Required: No

## See Also
<a name="API_DelegationCapabilityParameter_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/DelegationCapabilityParameter)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/DelegationCapabilityParameter)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/DelegationCapabilityParameter)
