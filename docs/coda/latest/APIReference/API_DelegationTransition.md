---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_DelegationTransition.html
---

# DelegationTransition

A delegation as returned by the operations that accept, reject, or revoke it, and by the operations that accept or reject its renewal. For full detail, call GetDelegation.

## Contents
<a name="API_DelegationTransition_Contents"></a>

 ** CreatedAt **   <a name="CODA-Type-DelegationTransition-CreatedAt"></a>
The date and time when the delegation was created.
Type: Timestamp
Required: Yes

 ** DelegationArn **   <a name="CODA-Type-DelegationTransition-DelegationArn"></a>
The ARN of the delegation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}`
Required: Yes

 ** ExpiresAt **   <a name="CODA-Type-DelegationTransition-ExpiresAt"></a>
The date and time when the delegation and its grants expire.
Type: Timestamp
Required: Yes

 ** PackageArn **   <a name="CODA-Type-DelegationTransition-PackageArn"></a>
The ARN of the delegated package.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):package/[a-z0-9]{1,64}`
Required: Yes

 ** Status **   <a name="CODA-Type-DelegationTransition-Status"></a>
The status of the delegation.
Type: String
Valid Values: `REQUESTED | REJECTED | CANCELLED | ACCEPTED | REQUEST_EXPIRED | EXPIRED | REVOKED | SUSPENDED`
Required: Yes

 ** Target **   <a name="CODA-Type-DelegationTransition-Target"></a>
The target as the delegation was created: a single account, an entire organization, or specific organizational units (OUs).
Type: [DelegationTarget](API_DelegationTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** TargetAccountId **   <a name="CODA-Type-DelegationTransition-TargetAccountId"></a>
The account that the delegation is offered to and that accepts it: the target account, or the organization's management account for an organization or organizational unit (OU) target. An OU target does not cover this account. For the full scope, see the delegation's `Target`.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-DelegationTransition-UpdatedAt"></a>
The date and time when the delegation was last updated.
Type: Timestamp
Required: Yes

 ** AcceptanceAcknowledgments **   <a name="CODA-Type-DelegationTransition-AcceptanceAcknowledgments"></a>
The acknowledgments that the customer made when accepting the delegation.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Valid Values: `POLICY_AND_SCOPE_REVIEWED`
Required: No

 ** AcceptedAt **   <a name="CODA-Type-DelegationTransition-AcceptedAt"></a>
The date and time when the delegation was accepted.
Type: Timestamp
Required: No

 ** Description **   <a name="CODA-Type-DelegationTransition-Description"></a>
A description of the delegation, set by the service provider and shown to the customer. It cannot be changed after creation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** RenewalStatus **   <a name="CODA-Type-DelegationTransition-RenewalStatus"></a>
The status of the delegation's most recent renewal. `Status` remains `ACCEPTED` throughout a renewal.
Type: String
Valid Values: `PENDING_RENEWAL | RENEWED | RENEWAL_REJECTED | RENEWAL_REQUEST_EXPIRED`
Required: No

 ** RevokedAt **   <a name="CODA-Type-DelegationTransition-RevokedAt"></a>
The date and time when the delegation was revoked.
Type: Timestamp
Required: No

 ** StatusReason **   <a name="CODA-Type-DelegationTransition-StatusReason"></a>
The reason most recently given when the delegation was rejected or revoked, or when a renewal was rejected.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

## See Also
<a name="API_DelegationTransition_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/DelegationTransition)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/DelegationTransition)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/DelegationTransition)
