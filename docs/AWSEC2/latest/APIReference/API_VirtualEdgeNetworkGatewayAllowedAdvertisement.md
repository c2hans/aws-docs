---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VirtualEdgeNetworkGatewayAllowedAdvertisement.html
---

# VirtualEdgeNetworkGatewayAllowedAdvertisement

Describes an allowed advertisement for a virtual edge network gateway.

## Contents
<a name="API_VirtualEdgeNetworkGatewayAllowedAdvertisement_Contents"></a>

 ** ipamPoolId **
The ID of the IPAM pool that manages the CIDR block.
Type: String
Required: No

 ** ipv4CidrBlock **
The IPv4 CIDR block that the virtual edge network gateway is allowed to advertise.
Type: String
Required: No

 ** ipv6CidrBlock **
The IPv6 CIDR block that the virtual edge network gateway is allowed to advertise.
Type: String
Required: No

 ** ownerId **
The ID of the AWS account that owns the allowed advertisement.
Type: String
Required: No

 ** state **
The state of the allowed advertisement.
Type: String
Valid Values: `create-in-progress | create-complete | create-failed | delete-in-progress | delete-complete | delete-failed`
Required: No

 ** stateReason **
The reason for the current state of the allowed advertisement.
Type: String
Required: No

 ** TypeSet.N **
The locations where the CIDR block can be advertised.
Type: Array of strings
Valid Values: `internet | aws-global-network`
Required: No

 ** virtualEdgeNetworkGatewayId **
The ID of the virtual edge network gateway.
Type: String
Required: No

## See Also
<a name="API_VirtualEdgeNetworkGatewayAllowedAdvertisement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/VirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/VirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/VirtualEdgeNetworkGatewayAllowedAdvertisement)
