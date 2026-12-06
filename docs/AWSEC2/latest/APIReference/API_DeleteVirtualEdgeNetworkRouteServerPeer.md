---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteVirtualEdgeNetworkRouteServerPeer.html
---

# DeleteVirtualEdgeNetworkRouteServerPeer

Deletes a virtual edge network route server peer.

## Request Parameters
<a name="API_DeleteVirtualEdgeNetworkRouteServerPeer_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **ClientToken**
Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).
Type: String
Required: No

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **VirtualEdgeNetworkRouteServerPeerId**
The ID of the route server peer.
Type: String
Required: Yes

## Response Elements
<a name="API_DeleteVirtualEdgeNetworkRouteServerPeer_ResponseElements"></a>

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
<a name="API_DeleteVirtualEdgeNetworkRouteServerPeer_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DeleteVirtualEdgeNetworkRouteServerPeer_Examples"></a>

### Example – Delete a route server peer
<a name="API_DeleteVirtualEdgeNetworkRouteServerPeer_Example_1"></a>

This example deletes a route server peer.

#### Sample Request
<a name="API_DeleteVirtualEdgeNetworkRouteServerPeer_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DeleteVirtualEdgeNetworkRouteServerPeer
   &VirtualEdgeNetworkRouteServerPeerId=venrsp-1234567890abcdef0
   &ClientToken=550e8400-e29b-41d4-a716-446655440000
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DeleteVirtualEdgeNetworkRouteServerPeer_Example_1_Response"></a>

```xml
<DeleteVirtualEdgeNetworkRouteServerPeerResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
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
      <state>delete-in-progress</state>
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
</DeleteVirtualEdgeNetworkRouteServerPeerResponse>
```

## See Also
<a name="API_DeleteVirtualEdgeNetworkRouteServerPeer_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DeleteVirtualEdgeNetworkRouteServerPeer)
