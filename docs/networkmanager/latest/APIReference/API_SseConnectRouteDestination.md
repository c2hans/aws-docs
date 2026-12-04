---
source_url: https://docs.aws.amazon.com/networkmanager/latest/APIReference/API_SseConnectRouteDestination.html
---

# SseConnectRouteDestination

Describes a destination of an SSE connect route. Exactly one of the members is set.

## Contents
<a name="API_SseConnectRouteDestination_Contents"></a>

 ** CoreNetworkDestination **   <a name="networkmanager-Type-SseConnectRouteDestination-CoreNetworkDestination"></a>
The core network destination, if the route points to an SSE connect core network attachment.
Type: [SseRouteCoreNetworkDestination](API_SseRouteCoreNetworkDestination.md) object
Required: No

 ** SseDestination **   <a name="networkmanager-Type-SseConnectRouteDestination-SseDestination"></a>
The SSE provider destination, if the route points to the SSE provider.
Type: [SseRouteSseDestination](API_SseRouteSseDestination.md) object
Required: No

 ** TransitGatewayDestination **   <a name="networkmanager-Type-SseConnectRouteDestination-TransitGatewayDestination"></a>
The transit gateway destination, if the route points to an SSE connect transit gateway attachment.
Type: [SseRouteTransitGatewayDestination](API_SseRouteTransitGatewayDestination.md) object
Required: No

## See Also
<a name="API_SseConnectRouteDestination_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/networkmanager-2019-07-05/SseConnectRouteDestination)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/networkmanager-2019-07-05/SseConnectRouteDestination)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/networkmanager-2019-07-05/SseConnectRouteDestination)
