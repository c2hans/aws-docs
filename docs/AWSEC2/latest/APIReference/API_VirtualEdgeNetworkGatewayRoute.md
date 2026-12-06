---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRoute.html
---

# VirtualEdgeNetworkGatewayRoute

Describes a static route in a virtual edge network gateway route table.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRoute_Contents"></a>

 ** ipv4DestinationCidrBlock **
The IPv4 CIDR block used for the destination match.
Type: String
Required: No

 ** ipv6DestinationCidrBlock **
The IPv6 CIDR block used for the destination match.
Type: String
Required: No

 ** mtu **
The maximum transmission unit (MTU), in bytes, for the route. The MTU is 1500 for routes with the target type `internet`, and 8500 for other routes.
Type: Integer
Required: No

 ** ownerId **
The ID of the AWS account that owns the route.
Type: String
Required: No

 ** ReachabilityScopeSet.N **
The reachability scopes of the route, which determine where the route is advertised.
Type: Array of strings
Valid Values: `internet | aws-global-network`
Required: No

 ** routePreference **
The route preference. The gateway uses the most specific route that matches a destination. When routes for the same destination conflict, the route with the lowest route preference takes precedence. The default is 1 for static routes and 100 for routes learned from route server peers.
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

 ** virtualEdgeNetworkGatewayRouteTableId **
The ID of the virtual edge network gateway route table.
Type: String
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayRoute_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRoute)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRoute)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRoute)
