---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVirtualEdgeNetworkRouteServerPeer.html
---

# CreateVirtualEdgeNetworkRouteServerPeer

Creates a virtual edge network route server peer in a secondary subnet.

A route server peer authorizes Border Gateway Protocol (BGP) sessions between a route server endpoint and your instances that run a BGP daemon in the secondary subnet.

Each secondary subnet has two route server endpoints, `endpoint-1` and `endpoint-2`. Each route server peer connects to one endpoint, so for redundancy, create a route server peer for each endpoint with the same settings.

## Request Parameters
<a name="API_CreateVirtualEdgeNetworkRouteServerPeer_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **AmazonSideAsn**
The autonomous system number (ASN) for the Amazon side of the BGP session. The ASN must be a private ASN in the range 64512-65534 or 4200000000-4294967294.
Type: Long
Required: Yes

 **BgpOptions**
The BGP options for the route server peer.
Type: [VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest](API_VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest.md) object
Required: Yes

 **ClientToken**
Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).
Type: String
Required: No

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Ipv4PeerAddressRange**
The IPv4 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint. Specify `Ipv4PeerAddressRange` for an IPv4 secondary subnet or `Ipv6PeerAddressRange` for an IPv6 secondary subnet, but not both. The range must be within the CIDR block of the secondary subnet and must not include the subnet's reserved IP addresses. It must not overlap the peer address range of another route server peer on the same route server endpoint. Route server peers on different endpoints can use the same range, which is the expected configuration for a redundant pair.
Type: String
Required: No

 **Ipv6PeerAddressRange**
The IPv6 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint. Specify `Ipv4PeerAddressRange` for an IPv4 secondary subnet or `Ipv6PeerAddressRange` for an IPv6 secondary subnet, but not both. The range must be within the CIDR block of the secondary subnet and must not include the subnet's reserved IP addresses. It must not overlap the peer address range of another route server peer on the same route server endpoint. Route server peers on different endpoints can use the same range, which is the expected configuration for a redundant pair.
Type: String
Required: No

 **RouteServerEndpoint**
The route server endpoint in the secondary subnet to peer with. Each route server peer connects to one endpoint, and each endpoint is an independent BGP speaker.
For redundancy, create a route server peer for each endpoint, with the same peer address range, ASNs, and BGP options. If you create a peer for only one endpoint, BGP sessions to the other endpoint don't come up and you have no route server redundancy.
Type: String
Valid Values: `endpoint-1 | endpoint-2`
Required: No

 **SecondarySubnetId**
The ID of the secondary subnet in which to create the route server peer.
Type: String
Required: Yes

 **TagSpecification.N**
The tags to assign to the route server peer.
Type: Array of [TagSpecification](API_TagSpecification.md) objects
Required: No

## Response Elements
<a name="API_CreateVirtualEdgeNetworkRouteServerPeer_ResponseElements"></a>

The following elements are returned by the service.

 **clientToken**
Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.
Type: String

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkRouteServerPeer**
Information about the route server peer.
Type: [VirtualEdgeNetworkRouteServerPeer](API_VirtualEdgeNetworkRouteServerPeer.md) object

## Errors
<a name="API_CreateVirtualEdgeNetworkRouteServerPeer_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateVirtualEdgeNetworkRouteServerPeer_Examples"></a>

### Example – Create a route server peer with BFD
<a name="API_CreateVirtualEdgeNetworkRouteServerPeer_Example_1"></a>

This example creates a route server peer for `endpoint-1` (10.0.0.3) that uses BFD. For redundancy, make a second call with `RouteServerEndpoint` set to `endpoint-2`.

#### Sample Request
<a name="API_CreateVirtualEdgeNetworkRouteServerPeer_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=CreateVirtualEdgeNetworkRouteServerPeer
   &SecondarySubnetId=ss-1234567890abcdef0
   &AmazonSideAsn=64512
   &BgpOptions.PeerAsn=65001
   &BgpOptions.PeerLivenessDetection=bfd
   &BgpOptions.BfdConfiguration.Duration=100
   &BgpOptions.BfdConfiguration.Multiplier=3
   &Ipv4PeerAddressRange=10.0.0.16/29
   &RouteServerEndpoint=endpoint-1
   &ClientToken=550e8400-e29b-41d4-a716-446655440000
   &TagSpecification.1.ResourceType=virtual-edge-network-route-server-peer
   &TagSpecification.1.Tag.1.Key=Name
   &TagSpecification.1.Tag.1.Value=Prod%20Route%20Server%20Peer
   &TagSpecification.1.Tag.2.Key=Environment
   &TagSpecification.1.Tag.2.Value=Production
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateVirtualEdgeNetworkRouteServerPeer_Example_1_Response"></a>

```xml
<CreateVirtualEdgeNetworkRouteServerPeerResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkRouteServerPeer>
      <virtualEdgeNetworkRouteServerPeerId>venrsp-1234567890abcdef0</virtualEdgeNetworkRouteServerPeerId>
      <virtualEdgeNetworkRouteServerPeerArn>arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-route-server-peer/venrsp-1234567890abcdef0</virtualEdgeNetworkRouteServerPeerArn>
      <secondarySubnetId>ss-1234567890abcdef0</secondarySubnetId>
      <ownerId>111122223333</ownerId>
      <availabilityZoneId>use1-az1</availabilityZoneId>
      <availabilityZone>us-east-1a</availabilityZone>
      <amazonSideAsn>64512</amazonSideAsn>
      <ipv4PeerAddressRange>10.0.0.16/29</ipv4PeerAddressRange>
      <bgpOptions>
         <peerAsn>65001</peerAsn>
         <peerLivenessDetection>bfd</peerLivenessDetection>
         <bfdConfiguration>
            <duration>100</duration>
            <multiplier>3</multiplier>
         </bfdConfiguration>
      </bgpOptions>
      <state>create-in-progress</state>
      <tagSet>
         <item>
            <key>Name</key>
            <value>Prod Route Server Peer</value>
         </item>
         <item>
            <key>Environment</key>
            <value>Production</value>
         </item>
      </tagSet>
      <routeServerEndpoint>endpoint-1</routeServerEndpoint>
   </virtualEdgeNetworkRouteServerPeer>
   <clientToken>550e8400-e29b-41d4-a716-446655440000</clientToken>
</CreateVirtualEdgeNetworkRouteServerPeerResponse>
```

## See Also
<a name="API_CreateVirtualEdgeNetworkRouteServerPeer_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateVirtualEdgeNetworkRouteServerPeer)
