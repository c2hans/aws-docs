---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkRouteServerPeer.html
---

# VirtualEdgeNetworkRouteServerPeer

Describes a virtual edge network route server peer. Routes that your instances advertise over its BGP sessions are added to the routing information base (RIB) of the associated gateway route table.

## Contents
<a name="API_VirtualEdgeNetworkRouteServerPeer_Contents"></a>

 ** amazonSideAsn **
The autonomous system number (ASN) for the Amazon side of the BGP session.
Type: Long
Required: No

 ** availabilityZone **
The Availability Zone of the route server peer.
Type: String
Required: No

 ** availabilityZoneId **
The ID of the Availability Zone of the route server peer.
Type: String
Required: No

 ** bgpOptions **
The BGP options for the route server peer.
Type: [VirtualEdgeNetworkRouteServerPeerBgpOptions](API_VirtualEdgeNetworkRouteServerPeerBgpOptions.md) object
Required: No

 ** ipv4PeerAddressRange **
The IPv4 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint.
Type: String
Required: No

 ** ipv6PeerAddressRange **
The IPv6 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint.
Type: String
Required: No

 ** ownerId **
The ID of the AWS account that owns the route server peer.
Type: String
Required: No

 ** routeServerEndpoint **
The route server endpoint that the route server peer connects to.
Type: String
Valid Values: `endpoint-1 | endpoint-2`
Required: No

 ** secondarySubnetId **
The ID of the secondary subnet.
Type: String
Required: No

 ** state **
The state of the route server peer.
Type: String
Valid Values: `create-in-progress | create-complete | create-failed | delete-in-progress | delete-complete | delete-failed`
Required: No

 ** stateReason **
The reason for the current state of the route server peer.
Type: String
Required: No

 ** TagSet.N **
The tags assigned to the route server peer.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** virtualEdgeNetworkRouteServerPeerArn **
The Amazon Resource Name (ARN) of the route server peer.
Type: String
Required: No

 ** virtualEdgeNetworkRouteServerPeerId **
The ID of the route server peer.
Type: String
Required: No

## See Also
<a name="API_VirtualEdgeNetworkRouteServerPeer_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkRouteServerPeer)
