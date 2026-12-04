---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_SseConnectTransitGatewayAttachmentStateReason.html
---

# SseConnectTransitGatewayAttachmentStateReason

Describes the reason for the state of an SSE connect transit gateway attachment.

## Contents
<a name="API_SseConnectTransitGatewayAttachmentStateReason_Contents"></a>

 ** Code **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachmentStateReason-Code"></a>
The reason code. `TRANSIT_GATEWAY_OWNER_REJECTED` means that the transit gateway owner rejected the attachment.
Type: String
Valid Values: `TRANSIT_GATEWAY_OWNER_REJECTED`
Required: No

 ** Message **   <a name="networkmanager-Type-SseConnectTransitGatewayAttachmentStateReason-Message"></a>
A message that describes the reason for the state.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 10000000.
Pattern: `[\s\S]*`
Required: No

## See Also
<a name="API_SseConnectTransitGatewayAttachmentStateReason_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/SseConnectTransitGatewayAttachmentStateReason)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/SseConnectTransitGatewayAttachmentStateReason)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/SseConnectTransitGatewayAttachmentStateReason)
