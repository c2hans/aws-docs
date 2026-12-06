---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRouteTargetRequest.html
---

# VirtualEdgeNetworkGatewayRouteTargetRequest

Describes a target of a virtual edge network gateway route.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRouteTargetRequest_Contents"></a>

 ** Ipv4Address **
The IPv4 address of the target.
Type: String
Required: No

 ** Ipv6Address **
The IPv6 address of the target.
Type: String
Required: No

 ** SecondaryInterfaceId **
The ID of the secondary interface.
Type: String
Required: No

 ** SecondarySubnetId **
The ID of the secondary subnet.
Type: String
Required: No

 ** Weight **
The weight of the target. A weight of 1 sends traffic to the target. A weight of 0 stops sending traffic to the target. The default is 1.
Type: Integer
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayRouteTargetRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTargetRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTargetRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTargetRequest)
