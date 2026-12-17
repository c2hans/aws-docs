---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_CapabilityGrantDetail.html
---

# CapabilityGrantDetail

A capability grant for one capability of an accepted delegation in one linked account. A `DELEGATION_AND_ACCESS` grant has an IAM role in the linked account; a `DELEGATION_ONLY` grant is an entitlement with no role.

## Contents
<a name="API_CapabilityGrantDetail_Contents"></a>

 ** CapabilityArn **   <a name="CODA-Type-CapabilityGrantDetail-CapabilityArn"></a>
The ARN of the capability that the grant was issued against.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):capability/[a-z0-9]{1,64}`
Required: Yes

 ** CapabilityGrantArn **   <a name="CODA-Type-CapabilityGrantDetail-CapabilityGrantArn"></a>
The ARN of the grant.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:capability-grant/[a-z0-9]{1,64}`
Required: Yes

 ** CreatedAt **   <a name="CODA-Type-CapabilityGrantDetail-CreatedAt"></a>
The date and time when the grant was created.
Type: Timestamp
Required: Yes

 ** DelegationArn **   <a name="CODA-Type-CapabilityGrantDetail-DelegationArn"></a>
The ARN of the delegation that the grant belongs to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}`
Required: Yes

 ** LinkedAccountArn **   <a name="CODA-Type-CapabilityGrantDetail-LinkedAccountArn"></a>
The ARN of the linked account that the grant is for. For a `DELEGATION_AND_ACCESS` grant, the grant's IAM role is in this account.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}`
Required: Yes

 ** Status **   <a name="CODA-Type-CapabilityGrantDetail-Status"></a>
The status of the grant.
Type: String
Valid Values: `ACTIVE | FAILED | INACTIVE | REVOKED | SUSPENDED`
Required: Yes

 ** Type **   <a name="CODA-Type-CapabilityGrantDetail-Type"></a>
The type of the grant.
Type: String
Valid Values: `DELEGATION_AND_ACCESS | DELEGATION_ONLY`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-CapabilityGrantDetail-UpdatedAt"></a>
The date and time when the grant was last updated.
Type: Timestamp
Required: Yes

 ** Parameters **   <a name="CODA-Type-CapabilityGrantDetail-Parameters"></a>
The parameter values of the grant, as supplied on its delegation.
Type: Array of [ParameterValue](API_ParameterValue.md) objects
Array Members: Minimum number of 0 items. Maximum number of 5 items.
Required: No

 ** RoleArn **   <a name="CODA-Type-CapabilityGrantDetail-RoleArn"></a>
The ARN of the IAM role provisioned for the grant. This member is present only for `DELEGATION_AND_ACCESS` grants.
Type: String
Length Constraints: Minimum length of 20. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:iam::[0-9]{12}:role/.+`
Required: No

 ** Tags **   <a name="CODA-Type-CapabilityGrantDetail-Tags"></a>
The tags attached to the grant.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

## See Also
<a name="API_CapabilityGrantDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/CapabilityGrantDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/CapabilityGrantDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/CapabilityGrantDetail)
