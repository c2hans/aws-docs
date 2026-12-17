---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_DelegationDetail.html
---

# DelegationDetail

A service provider's offer to provision one or more capabilities in a customer account, or in an organization or organizational units (OUs) in AWS Organizations.

A delegation in `REJECTED`, `CANCELLED`, `REQUEST_EXPIRED`, `EXPIRED`, or `REVOKED` status continues to appear in ListDelegations results.

## Contents
<a name="API_DelegationDetail_Contents"></a>

 ** CreatedAt **   <a name="CODA-Type-DelegationDetail-CreatedAt"></a>
The date and time when the delegation was created.
Type: Timestamp
Required: Yes

 ** DelegationArn **   <a name="CODA-Type-DelegationDetail-DelegationArn"></a>
The ARN of the delegation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}`
Required: Yes

 ** ExpiresAt **   <a name="CODA-Type-DelegationDetail-ExpiresAt"></a>
The date and time when the delegation and its grants expire.
Type: Timestamp
Required: Yes

 ** PackageArn **   <a name="CODA-Type-DelegationDetail-PackageArn"></a>
The ARN of the delegated package.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):package/[a-z0-9]{1,64}`
Required: Yes

 ** Status **   <a name="CODA-Type-DelegationDetail-Status"></a>
The status of the delegation.
Type: String
Valid Values: `REQUESTED | REJECTED | CANCELLED | ACCEPTED | REQUEST_EXPIRED | EXPIRED | REVOKED | SUSPENDED`
Required: Yes

 ** Target **   <a name="CODA-Type-DelegationDetail-Target"></a>
The target as the delegation was created: a single account, an entire organization, or specific organizational units (OUs).
Type: [DelegationTarget](API_DelegationTarget.md) object
 **Note: **This object is a Union. Only one member of this object can be specified or returned.
Required: Yes

 ** TargetAccountId **   <a name="CODA-Type-DelegationDetail-TargetAccountId"></a>
The account that the delegation is offered to and that accepts it: the target account, or the organization's management account for an organization or organizational unit (OU) target. An OU target does not cover this account. For the full scope, see the delegation's `Target`.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-DelegationDetail-UpdatedAt"></a>
The date and time when the delegation was last updated.
Type: Timestamp
Required: Yes

 ** AcceptanceAcknowledgments **   <a name="CODA-Type-DelegationDetail-AcceptanceAcknowledgments"></a>
The acknowledgments that the customer made when accepting the delegation.
Type: Array of strings
Array Members: Minimum number of 1 item. Maximum number of 10 items.
Valid Values: `POLICY_AND_SCOPE_REVIEWED`
Required: No

 ** AcceptedAt **   <a name="CODA-Type-DelegationDetail-AcceptedAt"></a>
The date and time when the delegation was accepted.
Type: Timestamp
Required: No

 ** DefaultAccessGroupArn **   <a name="CODA-Type-DelegationDetail-DefaultAccessGroupArn"></a>
The ARN of the access group that capability grants are associated with when the delegation is accepted. This member is returned only to the service provider that created the delegation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:access-group/[a-z0-9]{1,64}`
Required: No

 ** Description **   <a name="CODA-Type-DelegationDetail-Description"></a>
A description of the delegation, set by the service provider and shown to the customer. It cannot be changed after creation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** Message **   <a name="CODA-Type-DelegationDetail-Message"></a>
The message most recently delivered to the customer: from the original offer, or the latest renewal proposal.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 4096.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** ProposedExpiresAt **   <a name="CODA-Type-DelegationDetail-ProposedExpiresAt"></a>
The expiration date and time that the service provider most recently proposed in a renewal. The proposal is pending only while `RenewalStatus` is `PENDING_RENEWAL`. After a rejection, this member keeps the rejected value. After an acceptance, this member is removed and `ExpiresAt` has the accepted value.
Type: Timestamp
Required: No

 ** RenewalStatus **   <a name="CODA-Type-DelegationDetail-RenewalStatus"></a>
The status of the delegation's most recent renewal. `Status` remains `ACCEPTED` throughout a renewal.
Type: String
Valid Values: `PENDING_RENEWAL | RENEWED | RENEWAL_REJECTED | RENEWAL_REQUEST_EXPIRED`
Required: No

 ** RevokedAt **   <a name="CODA-Type-DelegationDetail-RevokedAt"></a>
The date and time when the delegation was revoked.
Type: Timestamp
Required: No

 ** RoleTags **   <a name="CODA-Type-DelegationDetail-RoleTags"></a>
The tags applied to the IAM roles provisioned in linked accounts.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 25 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

 ** StatusReason **   <a name="CODA-Type-DelegationDetail-StatusReason"></a>
The reason most recently given when the delegation was rejected or revoked, or when a renewal was rejected.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** Tags **   <a name="CODA-Type-DelegationDetail-Tags"></a>
The tags attached to the delegation. This member is returned only to the service provider that created the delegation.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

 ** TargetName **   <a name="CODA-Type-DelegationDetail-TargetName"></a>
A label that the service provider assigns to the delegation's target, such as the customer's name. It is returned only to the service provider that created the delegation and cannot be changed after creation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: No

## See Also
<a name="API_DelegationDetail_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/DelegationDetail)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/DelegationDetail)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/DelegationDetail)
