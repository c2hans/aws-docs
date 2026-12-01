---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_InvitationSummary.html
---

# InvitationSummary

A summary view of an invitation returned in list responses. Additional fields (such as `roleArn` and `updatedAt`) are available through `GetInvitation`.

## Contents
<a name="API_InvitationSummary_Contents"></a>

 ** inviteeAccountId **   <a name="assurance-Type-InvitationSummary-inviteeAccountId"></a>
The ID of the invited AWS account.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[0-9]{12}`
Required: Yes

 ** status **   <a name="assurance-Type-InvitationSummary-status"></a>
The current lifecycle state of the invitation.
Type: String
Valid Values: `PENDING | ACTIVE | REJECTED | REVOKED | EXPIRED`
Required: Yes

 ** expiresAt **   <a name="assurance-Type-InvitationSummary-expiresAt"></a>
The time when the invitation expires if not accepted. Present only while the invitation is PENDING.
Type: Timestamp
Required: No

## See Also
<a name="API_InvitationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/InvitationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/InvitationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/InvitationSummary)
