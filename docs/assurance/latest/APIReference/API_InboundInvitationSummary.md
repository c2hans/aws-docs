---
source_url: https://docs.aws.amazon.com/assurance/latest/APIReference/API_InboundInvitationSummary.html
---

# InboundInvitationSummary

A summary of an inbound invitation as returned by `ListInboundInvitations`. Because the operation returns only your own invitations, the invitee account ID is omitted.

## Contents
<a name="API_InboundInvitationSummary_Contents"></a>

 ** environmentArn **   <a name="assurance-Type-InboundInvitationSummary-environmentArn"></a>
The full ARN of the environment that extended the invitation to you.
Type: String
Length Constraints: Minimum length of 3. Maximum length of 2048.
Pattern: `(arn:aws[a-zA-Z-]*:assurance:[a-z0-9-]+:[0-9]{12}:environment/[a-zA-Z0-9][a-zA-Z0-9\-]*|[a-zA-Z0-9][a-zA-Z0-9\-]*)`
Required: Yes

 ** status **   <a name="assurance-Type-InboundInvitationSummary-status"></a>
The current lifecycle state of the invitation.
Type: String
Valid Values: `PENDING | ACTIVE | REJECTED | REVOKED | EXPIRED`
Required: Yes

 ** expiresAt **   <a name="assurance-Type-InboundInvitationSummary-expiresAt"></a>
The time when the invitation expires if not accepted. Present only while the invitation is PENDING.
Type: Timestamp
Required: No

## See Also
<a name="API_InboundInvitationSummary_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/assurance-2022-07-26/InboundInvitationSummary)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/assurance-2022-07-26/InboundInvitationSummary)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/assurance-2022-07-26/InboundInvitationSummary)
