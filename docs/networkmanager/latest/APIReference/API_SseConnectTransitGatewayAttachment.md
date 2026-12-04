---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_SseConnectTransitGatewayAttachment.html
---

# SseConnectTransitGatewayAttachment

Describes an attachment between an SSE connect and a transit gateway.

## Contents
<a name="API_SseConnectTransitGatewayAttachment_Contents"></a>

 ** CreatedAt **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-CreatedAt"></a>
The timestamp when the attachment was created.
Type: Timestamp
Required: No

 ** OwnerAccountId **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-OwnerAccountId"></a>
The ID of the account that owns the attachment.
Type: String
Length Constraints: Fixed length of 12.
Pattern: `[\s\S]*`
Required: No

 ** SseConnectId **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-SseConnectId"></a>
The ID of the SSE connect.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `^sse-connect-[0-9a-f]{8,17}$`
Required: No

 ** SseConnectTransitGatewayAttachmentArn **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-SseConnectTransitGatewayAttachmentArn"></a>
The ARN of the SSE connect transit gateway attachment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 500.
Pattern: `^arn:aws[a-z-]*:networkmanager::[0-9]{12}:sse-connect-tgw-attachment/sse-connect-tgw-attach-[0-9a-f]{17}$`
Required: No

 ** SseConnectTransitGatewayAttachmentId **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-SseConnectTransitGatewayAttachmentId"></a>
The ID of the SSE connect transit gateway attachment.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `^sse-connect-tgw-attach-[0-9a-f]{17}$`
Required: No

 ** State **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-State"></a>
The state of the attachment. Valid values:
+  `CREATING` – The attachment is being created.
+  `PENDING_ATTACHMENT_ACCEPTANCE` – The transit gateway owner must accept the attachment.
+  `AVAILABLE` – The attachment is available for routing.
+  `UPDATING` – An update is in progress.
+  `FAILED` – The attachment couldn't be created or updated.
+  `REJECTED` – The transit gateway owner rejected the attachment.
+  `DELETING` – The attachment is being deleted.
+  `DELETED` – The attachment was deleted.
Type: String
Valid Values: `CREATING | PENDING_ATTACHMENT_ACCEPTANCE | AVAILABLE | UPDATING | FAILED | REJECTED | DELETING | DELETED`
Required: No

 ** StateReason **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-StateReason"></a>
The reason for the current state of the attachment, if available.
Type: [SseConnectTransitGatewayAttachmentStateReason](API_SseConnectTransitGatewayAttachmentStateReason.md) object
Required: No

 ** Tags **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-Tags"></a>
The tags associated with the attachment.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** TransitGatewayArn **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-TransitGatewayArn"></a>
The ARN of the transit gateway.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 500.
Pattern: `[\s\S]*`
Required: No

 ** TransitGatewayAttachmentId **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-TransitGatewayAttachmentId"></a>
The ID of the underlying transit gateway attachment. Use this ID to accept or reject the attachment and to configure transit gateway route table association and propagation.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 50.
Pattern: `[\s\S]*`
Required: No

 ** UpdatedAt **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachment-UpdatedAt"></a>
The timestamp when the attachment was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_SseConnectTransitGatewayAttachment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/SseConnectTransitGatewayAttachment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/SseConnectTransitGatewayAttachment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/SseConnectTransitGatewayAttachment)
