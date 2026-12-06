---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayRouteTable.html
---

# VirtualEdgeNetworkGatewayRouteTable

Describes a virtual edge network gateway route table.

## Contents
<a name="API_VirtualEdgeNetworkGatewayRouteTable_Contents"></a>

 ** addressType **
The address family of the route table.
Type: String
Valid Values: `ipv4 | ipv6`
Required: No

 ** availabilityZone **
The Availability Zone of the route table.
Type: String
Required: No

 ** availabilityZoneId **
The ID of the Availability Zone of the route table.
Type: String
Required: No

 ** ownerId **
The ID of the AWS account that owns the route table.
Type: String
Required: No

 ** state **
The state of the route table.
Type: String
Valid Values: `create-in-progress | create-complete | create-failed | update-in-progress | update-complete | update-failed | delete-in-progress | delete-complete | delete-failed`
Required: No

 ** stateReason **
The reason for the current state of the route table.
Type: String
Required: No

 ** TagSet.N **
The tags assigned to the route table.
Type: Array of [Tag](API_Tag.md) objects
Required: No

 ** virtualEdgeNetworkGatewayId **
The ID of the virtual edge network gateway that contains the route table.
Type: String
Required: No

 ** virtualEdgeNetworkGatewayRouteTableArn **
The Amazon Resource Name (ARN) of the route table.
Type: String
Required: No

 ** virtualEdgeNetworkGatewayRouteTableId **
The ID of the route table.
Type: String
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayRouteTable_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTable)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTable)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayRouteTable)
