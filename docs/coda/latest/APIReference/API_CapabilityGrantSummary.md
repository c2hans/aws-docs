---
source_url: https://docs.aws.amazon.com/coda/latest/APIReference/API_CapabilityGrantSummary.html
---

# CapabilityGrantSummary

A capability grant as returned by ListCapabilityGrants. For full detail, call GetCapabilityGrant.

## Contents
<a name="API_CapabilityGrantSummary_Contents"></a>

 ** CapabilityArn **   <a name="CODA-Type-CapabilityGrantSummary-CapabilityArn"></a>
The ARN of the capability that the grant was issued against.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::(aws|[0-9]{12}):capability/[a-z0-9]{1,64}`
Required: Yes

 ** CapabilityGrantArn **   <a name="CODA-Type-CapabilityGrantSummary-CapabilityGrantArn"></a>
The ARN of the grant.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:capability-grant/[a-z0-9]{1,64}`
Required: Yes

 ** CreatedAt **   <a name="CODA-Type-CapabilityGrantSummary-CreatedAt"></a>
The date and time when the grant was created.
Type: Timestamp
Required: Yes

 ** DelegationArn **   <a name="CODA-Type-CapabilityGrantSummary-DelegationArn"></a>
The ARN of the delegation that the grant belongs to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:delegation/[a-z0-9]{1,64}`
Required: Yes

 ** LinkedAccountArn **   <a name="CODA-Type-CapabilityGrantSummary-LinkedAccountArn"></a>
The ARN of the linked account that the grant is for. For a `DELEGATION_AND_ACCESS` grant, the grant's IAM role is in this account.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 1011.
Pattern: `arn:aws[a-z0-9-]*:coda::[0-9]{12}:linked-account/[0-9]{12}`
Required: Yes

 ** Status **   <a name="CODA-Type-CapabilityGrantSummary-Status"></a>
The status of the grant.
Type: String
Valid Values: `ACTIVE | FAILED | INACTIVE | REVOKED | SUSPENDED`
Required: Yes

 ** Type **   <a name="CODA-Type-CapabilityGrantSummary-Type"></a>
The type of the grant.
Type: String
Valid Values: `DELEGATION_AND_ACCESS | DELEGATION_ONLY`
Required: Yes

 ** UpdatedAt **   <a name="CODA-Type-CapabilityGrantSummary-UpdatedAt"></a>
The date and time when the grant was last updated.
Type: Timestamp
Required: Yes

## See Also
<a name="API_CapabilityGrantSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/coda-2026-10-07/CapabilityGrantSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/coda-2026-10-07/CapabilityGrantSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/coda-2026-10-07/CapabilityGrantSummary)
