---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecondarySubnet.html
---

# SecondarySubnet

Describes a secondary subnet.

## Contents
<a name="API_SecondarySubnet_Contents"></a>

 ** availabilityZone **
The Availability Zone of the secondary subnet.
Type: String
Required: No

 ** availabilityZoneId **
The ID of the Availability Zone of the secondary subnet.
Type: String
Required: No

 ** Ipv4CidrBlockAssociationSet.N **
Information about the IPv4 CIDR blocks associated with the secondary subnet.
Type: Array of [SecondarySubnetIpv4CidrBlockAssociation](API_SecondarySubnetIpv4CidrBlockAssociation.md) objects
Required: No

 ** Ipv6CidrBlockAssociationSet.N **
Information about the IPv6 CIDR blocks associated with the secondary subnet. This value is returned only for secondary subnets in `virtual-edge` secondary networks.
Type: Array of [SecondarySubnetIpv6CidrBlockAssociation](API_SecondarySubnetIpv6CidrBlockAssociation.md) objects
Required: No

 ** ownerId **
The ID of the AWS account that owns the secondary subnet.
Type: String
Required: No

 ** secondaryNetworkId **
The ID of the secondary network.
Type: String
Required: No

 ** secondaryNetworkType **
The type of the secondary network.
Type: String
Valid Values: `rdma | virtual-edge`
Required: No

 ** secondarySubnetArn **
The Amazon Resource Name (ARN) of the secondary subnet.
Type: String
Required: No

 ** secondarySubnetId **
The ID of the secondary subnet.
Type: String
Required: No

 ** state **
The state of the secondary subnet.
Type: String
Valid Values: `create-in-progress | create-complete | create-failed | delete-in-progress | delete-complete | delete-failed`
Required: No

 ** stateReason **
The reason for the current state of the secondary subnet.
Type: String
Required: No

 ** TagSet.N **
The tags assigned to the secondary subnet.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## See Also
<a name="API_SecondarySubnet_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/SecondarySubnet)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/SecondarySubnet)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/SecondarySubnet)
