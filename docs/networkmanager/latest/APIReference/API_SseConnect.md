---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_SseConnect.html
---

# SseConnect

Describes an SSE connect, which connects your transit gateways or core network to an SSE provider.

## Contents
<a name="API_SseConnect_Contents"></a>

 ** AttachmentRegions **   <a name="networkmanager-Type-SseConnect-AttachmentRegions"></a>
The Regions where the SSE connect has attachments.
Type: Array of [SseConnectAttachmentRegion](API_SseConnectAttachmentRegion.md) objects
Array Members: Minimum number of 0 items. Maximum number of 30 items.
Required: No

 ** CreatedAt **   <a name="networkmanager-Type-SseConnect-CreatedAt"></a>
The timestamp when the SSE connect was created.
Type: Timestamp
Required: No

 ** Description **   <a name="networkmanager-Type-SseConnect-Description"></a>
The description of the SSE connect.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 256.
Pattern: `[\s\S]*`
Required: No

 ** PartnerLinkStatus **   <a name="networkmanager-Type-SseConnect-PartnerLinkStatus"></a>
The status of the link between the SSE connect and your account with the SSE provider. The link status is separate from the state of the SSE connect. Link the SSE connect before you add attachments.
+  `PENDING` – Account linking is in progress.
+  `LINKED` – Account linking is complete.
+  `NOT_LINKED` – The SSE connect isn't linked to an account with the SSE provider.
Type: String
Valid Values: `PENDING | LINKED | NOT_LINKED`
Required: No

 ** SseConnectArn **   <a name="networkmanager-Type-SseConnect-SseConnectArn"></a>
The ARN of the SSE connect.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 500.
Pattern: `^arn:aws[a-z-]*:networkmanager::[0-9]{12}:sse-connect/sse-connect-[0-9a-f]{8,17}$`
Required: No

 ** SseConnectId **   <a name="networkmanager-Type-SseConnect-SseConnectId"></a>
The ID of the SSE connect.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 50.
Pattern: `^sse-connect-[0-9a-f]{8,17}$`
Required: No

 ** SseRegions **   <a name="networkmanager-Type-SseConnect-SseRegions"></a>
The Regions where the SSE connect peers with the SSE provider, and the peer health in each Region.
Type: Array of [SseConnectSseRegion](API_SseConnectSseRegion.md) objects
Array Members: Minimum number of 2 items. Maximum number of 30 items.
Required: No

 ** SseVendor **   <a name="networkmanager-Type-SseConnect-SseVendor"></a>
The SSE provider.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: No

 ** State **   <a name="networkmanager-Type-SseConnect-State"></a>
The state of the SSE connect. Valid values:
+  `CREATING` – The SSE connect is being created.
+  `AVAILABLE` – The SSE connect is available for use.
+  `UPDATING` – An update is in progress.
+  `FAILED` – The operation didn't complete.
+  `DELETING` – The SSE connect is being deleted.
+  `DELETED` – The SSE connect was deleted.
Type: String
Valid Values: `CREATING | AVAILABLE | UPDATING | FAILED | DELETING | DELETED`
Required: No

 ** Tags **   <a name="networkmanager-Type-SseConnect-Tags"></a>
The tags associated with the SSE connect.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** UpdatedAt **   <a name="networkmanager-Type-SseConnect-UpdatedAt"></a>
The timestamp when the SSE connect was last updated.
Type: Timestamp
Required: No

## See Also
<a name="API_SseConnect_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/SseConnect)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/SseConnect)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/SseConnect)
