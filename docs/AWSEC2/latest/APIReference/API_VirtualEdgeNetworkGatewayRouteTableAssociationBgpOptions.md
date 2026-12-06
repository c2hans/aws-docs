---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions.html
---

# VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions

Describes the BGP options for routes advertised by route server peers in the associated secondary subnet.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions_Contents"></a>

 ** routeFilter **
The route filter for routes that route server peers advertise.
Type: [VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilter](API_VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilter.md) object
Required: No

 ** routePropagationEnabled **
Indicates whether routes that route server peers advertise are propagated to the forwarding information base (FIB).
Type: Boolean
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions)
