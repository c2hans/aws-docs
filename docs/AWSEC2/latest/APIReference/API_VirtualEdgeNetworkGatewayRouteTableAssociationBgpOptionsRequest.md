---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest.html
---

# VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest

Describes the BGP options for routes advertised by route server peers in the associated secondary subnet.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest_Contents"></a>

 ** RouteFilter **
The route filter for routes that route server peers advertise.
Type: [VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest](API_VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest.md) object
Required: No

 ** RoutePropagationEnabled **
Indicates whether to propagate routes that route server peers advertise to the forwarding information base (FIB). If `false`, route server peers can establish BGP sessions and their routes are added to the routing information base (RIB), but the routes are filtered out of the FIB. The default is `true`.
Type: Boolean
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest)
