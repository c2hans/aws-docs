---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRouteTableAssociation.html
---

# VirtualEdgeNetworkGatewayRouteTableAssociation

Describes an association between a virtual edge network gateway route table and a secondary subnet.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRouteTableAssociation_Contents"></a>

 ** availabilityZone **
The Availability Zone of the association.
Type: String
Required: No

 ** availabilityZoneId **
The ID of the Availability Zone of the association.
Type: String
Required: No

 ** bgpOptions **
The BGP options for routes advertised by route server peers in the secondary subnet.
Type: [VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions](API_VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptions.md) object
Required: No

 ** ownerId **
The ID of the AWS account that owns the association.
Type: String
Required: No

 ** secondarySubnetId **
The ID of the secondary subnet.
Type: String
Required: No

 ** state **
The state of the association.
Type: String
Valid Values: `create-in-progress | create-complete | create-failed | update-in-progress | update-complete | update-failed | delete-in-progress | delete-complete | delete-failed`
Required: No

 ** stateReason **
The reason for the current state of the association.
Type: String
Required: No

 ** TagSet.N **
The tags assigned to the association.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** virtualEdgeNetworkGatewayRouteTableAssociationArn **
The Amazon Resource Name (ARN) of the association.
Type: String
Required: No

 ** virtualEdgeNetworkGatewayRouteTableAssociationId **
The ID of the association.
Type: String
Required: No

 ** virtualEdgeNetworkGatewayRouteTableId **
The ID of the virtual edge network gateway route table.
Type: String
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayRouteTableAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTableAssociation)
