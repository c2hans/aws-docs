---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRouteRequest.html
---

# VirtualEdgeNetworkGatewayRouteRequest

Describes a static route to create in a virtual edge network gateway route table.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRouteRequest_Contents"></a>

 ** Ipv4DestinationCidrBlock **
The IPv4 CIDR block used for the destination match. You must specify either `Ipv4DestinationCidrBlock` or `Ipv6DestinationCidrBlock`, but not both, and it must match the address family of the route table.
Type: String
Required: No

 ** Ipv6DestinationCidrBlock **
The IPv6 CIDR block used for the destination match. You must specify either `Ipv4DestinationCidrBlock` or `Ipv6DestinationCidrBlock`, but not both, and it must match the address family of the route table.
Type: String
Required: No

 ** ReachabilityScope.N **
The reachability scopes of the route, which determine where the route is advertised. You can specify reachability scopes only for routes with the target type `subnet`. If you don't specify a reachability scope, the route isn't advertised.
Type: Array of strings
Valid Values: `internet | aws-global-network`
Required: No

 ** RoutePreference **
The route preference. The gateway uses the most specific route that matches a destination. When routes for the same destination conflict, the route with the lowest route preference takes precedence. Valid values are from 0 to 255. The default is 1.
Type: Integer
Required: No

 ** Target.N **
The targets of the route. For the target type `subnet`, you must specify at least one target. For the target types `blackhole` and `internet`, you can't specify targets.
Type: Array of [VirtualEdgeNetworkGatewayRouteTargetRequest](API_VirtualEdgeNetworkGatewayRouteTargetRequest.md) objects
Required: No

 ** TargetType **
The type of target for the route, which determines where the gateway forwards matching traffic. Valid values:
+  `blackhole` – Drops matching traffic.
+  `internet` – Forwards matching traffic to the internet.
+  `subnet` – Forwards matching traffic to a secondary subnet.
Type: String
Valid Values: `blackhole | internet | subnet`
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayRouteRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteRequest)
