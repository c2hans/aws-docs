---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest.html
---

# VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest

Describes a route filter for a virtual edge network gateway route table association.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest_Contents"></a>

 ** MaxPrefixLength **
The maximum prefix length of routes that route server peers can advertise. Routes that are more specific are filtered out of the forwarding information base (FIB). For IPv4 route tables, the value must be between 12 and 28. For IPv6 route tables, the value must be between 44 and 64. If you don't specify a value, no maximum prefix length applies.
Type: Integer
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociationRouteFilterRequest)
