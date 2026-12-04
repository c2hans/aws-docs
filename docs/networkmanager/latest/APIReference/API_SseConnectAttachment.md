---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_SseConnectAttachment.html
---

# SseConnectAttachment

Describes an attachment between an SSE connect and a Cloud WAN core network.

## Contents
<a name="API_SseConnectAttachment_Contents"></a>

 ** Attachment **   <a name="networkmanager-Type-SseConnectAttachment-Attachment"></a>
The attachment details.
Type: [Attachment](API_Attachment.md) object
Required: No

 ** SseConnectArn **   <a name="networkmanager-Type-SseConnectAttachment-SseConnectArn"></a>
The ARN of the SSE connect.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 500.
Pattern: `^arn:aws[a-z-]*:networkmanager::[0-9]{12}:sse-connect/sse-connect-[0-9a-f]{8,17}$`
Required: No

## See Also
<a name="API_SseConnectAttachment_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/SseConnectAttachment)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/SseConnectAttachment)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/SseConnectAttachment)
