---
source_url: https://docs.aws.amazon.com/agent-registry-control/latest/APIReference/API_RegistryRecordPublisherAssociation.html
---

# RegistryRecordPublisherAssociation

The association between a registry record and a publisher.

## Contents
<a name="API_RegistryRecordPublisherAssociation_Contents"></a>

 ** publicIdentifier **   <a name="agentregistrycontrol-Type-RegistryRecordPublisherAssociation-publicIdentifier"></a>
The public identifier assigned to the registry record. It has the form `urn:air:authority:[category/...]name[:kind]`:
+  `authority` - The publisher's domain, prefixed by the subdomain if you specified one, in lowercase.
+  `category` - The categories that you specified, in order, each followed by `/`. Absent if you specified none.
+  `name` - The registry record's name.
+  `kind` - A suffix derived from the record type: `mcp` for `MCP`, `agent` for `AGENT` and `CUSTOM`, `skill` for `SKILL`, and `webbot` for `WEB_BOT`. Gateway records have no suffix.
For example, `urn:air:example.com:finance-agent`, `urn:air:agents.example.com:financial/money/finance-agent`, and `urn:air:example.com:weather:mcp`.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 512.
Pattern: `[uU][rR][nN]:[aA][iI][rR]:([a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}:([a-zA-Z0-9._~!$&'()*+,;=:@/-]|%[0-9a-fA-F]{2})+(\?\+([a-zA-Z0-9._~!$&'()*+,;=:@-]|%[0-9a-fA-F]{2})([a-zA-Z0-9._~!$&'()*+,;=:@/?-]|%[0-9a-fA-F]{2})*)?(\?=([a-zA-Z0-9._~!$&'()*+,;=:@-]|%[0-9a-fA-F]{2})([a-zA-Z0-9._~!$&'()*+,;=:@/?-]|%[0-9a-fA-F]{2})*)?(#([a-zA-Z0-9._~!$&'()*+,;=:@/?-]|%[0-9a-fA-F]{2})*)?`
Required: Yes

 ** publisherArn **   <a name="agentregistrycontrol-Type-RegistryRecordPublisherAssociation-publisherArn"></a>
The Amazon Resource Name (ARN) of the publisher that the registry record is associated with.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:aws(-[^:]+)?:[a-z0-9-]+::[0-9]{12}:[a-zA-Z0-9._/-]+`
Required: Yes

 ** status **   <a name="agentregistrycontrol-Type-RegistryRecordPublisherAssociation-status"></a>
The status of the association.
Type: String
Valid Values: `PENDING_APPROVAL | APPROVED | REJECTED | SUSPENDED`
Required: Yes

 ** statusReason **   <a name="agentregistrycontrol-Type-RegistryRecordPublisherAssociation-statusReason"></a>
The reason for the association's current status, such as why it is suspended. Present only when a reason is available.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 255.
Required: No

## See Also
<a name="API_RegistryRecordPublisherAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/agent-registry-control-2025-12-01/RegistryRecordPublisherAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/agent-registry-control-2025-12-01/RegistryRecordPublisherAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/agent-registry-control-2025-12-01/RegistryRecordPublisherAssociation)
