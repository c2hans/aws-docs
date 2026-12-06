---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRouteRibEntry.html
---

# VirtualEdgeNetworkGatewayRouteRibEntry

Describes a route in the routing information base (RIB) of a virtual edge network gateway route table.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRouteRibEntry_Contents"></a>

 ** announcementTarget **
The highest target to which the route is announced. `local` announces the route within the virtual edge network only. `aws-global-network` also announces it to the AWS global network. `internet` also announces it to the internet.
Type: String
Valid Values: `local | aws-global-network | internet`
Required: No

 ** asPathLength **
The length of the BGP AS path of the route.
Type: Integer
Required: No

 ** borderScope **
The scope of the route announcement on the AWS network. `region` announces it within the edge location's AWS Region. `continental` announces it within the edge location's continent. `global` announces it worldwide.
Type: String
Valid Values: `region | continental | global`
Required: No

 ** filtered **
Indicates whether the route is filtered out of the forwarding information base (FIB).
Type: Boolean
Required: No

 ** filteredReason **
The reason that the route is filtered out of the FIB.
+  `another-route-preferred` – BGP best-path selection prefers another route for the same prefix (higher local preference, shorter AS path, or lower MED).
+  `bogon-or-martian` – The route is for a bogon or martian prefix (an address range that shouldn't appear on the public internet) and is announced beyond the virtual edge network. Bogon prefixes include 0.0.0.0/0, 10.0.0.0/8, 100.64.0.0/10, 127.0.0.0/8, 169.254.0.0/16, 172.16.0.0/12, 192.0.2.0/24, 192.168.0.0/16, 198.51.100.0/24, 203.0.113.0/24, 240.0.0.0/4, ::/0, 2001:db8::/32, and fc00::/7.
+  `dampened` – The route is suppressed because it was repeatedly announced and withdrawn.
+  `internal-error` – The route is filtered because of an internal error.
+  `invalid-prepend-value` – The AS path prepend value is invalid. The prepend value must be between 1 and 3.
+  `invalid-scope-community-value` – The route carries a community with ASN 16509 and an unsupported function or value, or a public prefix doesn't carry an announcement community. The supported announcement communities are `16509:1:1000000`, `16509:1:2100000`, `16509:1:2200000`, `16509:1:2300000`, `16509:1:3110000`, `16509:1:3210000`, and `16509:1:3310000`.
+  `prefix-length-exceeded` – The route is more specific than the maximum prefix length of the route filter or the maximum prefix length for its announcement target. The maximum prefix length for IPv4 is /32 for `local`, /28 for `aws-global-network`, and /24 for `internet`. For IPv6, the maximum prefix length is /128 for `local`, /64 for `aws-global-network`, and /48 for `internet`.
+  `prefix-limit-exceeded` – The secondary network has reached the maximum number of routes learned from route server peers for the announcement target.
+  `prefix-not-allowed` – The route is for a public prefix that isn't covered by an allowed advertisement of the virtual edge network gateway.
+  `private-prefix-requires-community` – The route is for a private prefix and isn't limited to the virtual edge network. Private prefixes are 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, and 100.64.0.0/10 for IPv4, and unique local address prefixes in fd00::/8 outside fd00::/16 for IPv6. A private prefix must carry the `NO_EXPORT` community, the blackhole community `65535:666`, or the community `16509:1:1000000`.
+  `route-propagation-disabled` – Route propagation is disabled for the route table association.
+  `transit-violation` – A prefix learned from Direct Connect is re-advertised beyond the virtual edge network.
Type: String
Valid Values: `route-propagation-disabled | prefix-not-allowed | bogon-or-martian | prefix-length-exceeded | prefix-limit-exceeded | transit-violation | dampened | another-route-preferred | private-prefix-requires-community | invalid-prepend-value | invalid-scope-community-value | internal-error`
Required: No

 ** internetScope **
The scope of the route announcement on the internet. `city` announces it to the internet from the edge location's metro only.
Type: String
Valid Values: `city`
Required: No

 ** ipv4DestinationCidrBlock **
The IPv4 CIDR block used for the destination match.
Type: String
Required: No

 ** ipv6DestinationCidrBlock **
The IPv6 CIDR block used for the destination match.
Type: String
Required: No

 ** localPref **
The BGP local preference of the route.
Type: Integer
Required: No

 ** med **
The BGP multi-exit discriminator (MED) of the route.
Type: Integer
Required: No

 ** mtu **
The maximum transmission unit (MTU), in bytes, for the route.
Type: Integer
Required: No

 ** origin **
The origin of the route. Valid values:
+  `create-virtual-edge-network-gateway-route` – A static route.
+  `route-server-peer-endpoint-1` – A route learned from a route server peer on route server endpoint 1.
+  `route-server-peer-endpoint-2` – A route learned from a route server peer on route server endpoint 2.
Type: String
Valid Values: `create-virtual-edge-network-gateway-route | route-server-peer-endpoint-1 | route-server-peer-endpoint-2`
Required: No

 ** prependCount **
The number of times the AS path is prepended for the route, from 1 to 3. The value is 0 for blackhole routes.
Type: Integer
Required: No

 ** routePreference **
The route preference of the route.
Type: Integer
Required: No

 ** status **
The status of a route learned from a route server peer. Valid values:
+  `active` – Both route server endpoints report the same route.
+  `mismatch` – Only one route server endpoint reports the route, or the endpoints report different versions of it.
Static routes don't have a status.
Type: String
Valid Values: `active | mismatch`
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
<a name="API_VirtualEdgeNetworkGatewayRouteRibEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteRibEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteRibEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteRibEntry)
