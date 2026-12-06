---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRouteFibEntry.html
---

# VirtualEdgeNetworkGatewayRouteFibEntry

Describes a route in the forwarding information base (FIB) of a virtual edge network gateway route table.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRouteFibEntry_Contents"></a>

 ** ipv4DestinationCidrBlock **
The IPv4 CIDR block used for the destination match.
Type: String
Required: No

 ** ipv6DestinationCidrBlock **
The IPv6 CIDR block used for the destination match.
Type: String
Required: No

 ** mtu **
The maximum transmission unit (MTU), in bytes, for the route.
Type: Integer
Required: No

 ** TargetSet.N **
The targets that the route forwards traffic to. A target is one of the following:
+ A blackhole, which drops the traffic.
+ An IP address.
+ A secondary subnet.
+ The internet.
Type: Array of [VirtualEdgeNetworkGatewayRouteTarget](API_VirtualEdgeNetworkGatewayRouteTarget.md) objects
Required: No

 ** targetType **
The type of target for the route, which determines where the gateway forwards matching traffic. Valid values:
+  `blackhole` – Drops matching traffic.
+  `internet` – Forwards matching traffic to the internet.
+  `subnet` – Forwards matching traffic to a secondary subnet.
Type: String
Valid Values: `blackhole | internet | subnet`
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayRouteFibEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteFibEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteFibEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteFibEntry)
