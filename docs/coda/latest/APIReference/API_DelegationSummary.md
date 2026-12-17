---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_DelegationSummary.html
---

# DelegationSummary

A delegation as returned by ListDelegations. For full detail, call GetDelegation.

## Contents
<a name="API_DelegationSummary_Contents"></a>

 ** CreatedAt **   <a name="CODA-Type-DelegationSummary-CreatedAt"></a>
The date and time when the delegation was created.
Type: Timestamp
Required: Yes

 ** DelegationArn **   <a name="CODA-Type-DelegationSummary-DelegationArn"></a>
The ARN of the delegation.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}`
Required: Yes

 ** ExpiresAt **   <a name="CODA-Type-DelegationSummary-ExpiresAt"></a>
The date and time when the delegation and its grants expire.
Type: Timestamp
Required: Yes

 ** PackageArn **   <a name="CODA-Type-DelegationSummary-PackageArn"></a>
The ARN of the delegated package.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):package/[a-z0-9]{1,64}`
Required: Yes

 ** Status **   <a name="CODA-Type-DelegationSummary-Status"></a>
The status of the delegation.
Type: String
Valid Values: `REQUESTED | REJECTED | CANCELLED | ACCEPTED | REQUEST_EXPIRED | EXPIRED | REVOKED | SUSPENDED`
Required: Yes

 ** TargetAccountId **   <a name="CODA-Type-DelegationSummary-TargetAccountId"></a>
The account that the delegation is offered to and that accepts it: the target account, or the organization's management account for an organization or organizational unit (OU) target. An OU target does not cover this account. For the full scope, see the delegation's `Target`.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-DelegationSummary-UpdatedAt"></a>
The date and time when the delegation was last updated.
Type: Timestamp
Required: Yes

 ** AcceptedAt **   <a name="CODA-Type-DelegationSummary-AcceptedAt"></a>
The date and time when the delegation was accepted.
Type: Timestamp
Required: No

 ** Description **   <a name="CODA-Type-DelegationSummary-Description"></a>
A description of the delegation, set by the service provider and shown to the customer. It cannot be changed after creation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** RenewalStatus **   <a name="CODA-Type-DelegationSummary-RenewalStatus"></a>
The status of the delegation's most recent renewal. `Status` remains `ACCEPTED` throughout a renewal.
Type: String
Valid Values: `PENDING_RENEWAL | RENEWED | RENEWAL_REJECTED | RENEWAL_REQUEST_EXPIRED`
Required: No

 ** RevokedAt **   <a name="CODA-Type-DelegationSummary-RevokedAt"></a>
The date and time when the delegation was revoked.
Type: Timestamp
Required: No

 ** StatusReason **   <a name="CODA-Type-DelegationSummary-StatusReason"></a>
The reason most recently given when the delegation was rejected or revoked, or when a renewal was rejected.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 1024.
Pattern: `[^\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F]*`
Required: No

 ** Tags **   <a name="CODA-Type-DelegationSummary-Tags"></a>
The tags attached to the delegation. This member is returned only to the service provider that created the delegation.
Type: String to string map
Map Entries: Minimum number of 0 items. Maximum number of 50 items.
Key Length Constraints: Minimum length of 1. Maximum length of 128.
Key Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Value Length Constraints: Minimum length of 0. Maximum length of 256.
Value Pattern: `([\p{L}\p{Z}\p{N}_.:/=+\-@]*)`
Required: No

 ** TargetName **   <a name="CODA-Type-DelegationSummary-TargetName"></a>
A label that the service provider assigns to the delegation's target, such as the customer's name. It is returned only to the service provider that created the delegation and cannot be changed after creation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[^\u0000-\u001F\u007F-\u009F]*`
Required: No

## See Also
<a name="API_DelegationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/DelegationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/DelegationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/DelegationSummary)
