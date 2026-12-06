---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_InstanceSecondaryInterfaceSpecificationRequest.html
---

# InstanceSecondaryInterfaceSpecificationRequest

Describes a secondary interface specification for launching an instance.

## Contents
<a name="API_InstanceSecondaryInterfaceSpecificationRequest_Contents"></a>

 ** DeleteOnTermination **
Indicates whether the secondary interface is deleted when the instance is terminated.
The only supported value for this field is `true`.
Type: Boolean
Required: No

 ** DeviceIndex **
The device index for the secondary interface attachment.
Type: Integer
Required: No

 ** EnaQueueCount **
The number of ENA queues to create for the secondary interface. The value must be a power of 2 and can't exceed the maximum for each interface. The total for the interfaces on a network card can't exceed the network card's maximum. If you don't specify a value, Amazon EC2 uses the network card's default. Supported only for `virtual-edge` secondary networks.
Type: Integer
Required: No

 ** InterfaceType **
The type of secondary interface.
Type: String
Valid Values: `secondary`
Required: No

 ** Ipv6Address.N **
The IPv6 addresses to assign to the secondary interface. You can specify this parameter only for a secondary interface in an IPv6 secondary subnet. You can't specify both `Ipv6Addresses` and `Ipv6AddressCount`. Supported only for `virtual-edge` secondary networks.
Type: Array of [InstanceSecondaryInterfaceIpv6AddressRequest](API_InstanceSecondaryInterfaceIpv6AddressRequest.md) objects
Required: No

 ** Ipv6AddressCount **
The number of IPv6 addresses to assign to the secondary interface. The value must be greater than 0. You can specify this parameter only for a secondary interface in an IPv6 secondary subnet. You can't specify both `Ipv6Addresses` and `Ipv6AddressCount`. Supported only for `virtual-edge` secondary networks.
Type: Integer
Required: No

 ** NetworkCardIndex **
The index of the network card. The network card must support secondary interfaces.
Type: Integer
Required: No

 ** PrivateIpAddress.N **
The private IPv4 addresses to assign to the secondary interface.
Type: Array of [InstanceSecondaryInterfacePrivateIpAddressRequest](API_InstanceSecondaryInterfacePrivateIpAddressRequest.md) objects
Required: No

 ** PrivateIpAddressCount **
The number of private IPv4 addresses to assign to the secondary interface.
Type: Integer
Required: No

 ** SecondarySubnetId **
The ID of the secondary subnet.
Type: String
Required: No

 ** VlanMode **
The VLAN mode of the secondary interface. Required for secondary interfaces in `virtual-edge` secondary networks, and not supported for secondary interfaces in `rdma` secondary networks.
Type: String
Valid Values: `access`
Required: No

## See Also
<a name="API_InstanceSecondaryInterfaceSpecificationRequest_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/InstanceSecondaryInterfaceSpecificationRequest)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/InstanceSecondaryInterfaceSpecificationRequest)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/InstanceSecondaryInterfaceSpecificationRequest)
