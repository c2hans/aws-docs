---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement.html
---

# CreateVirtualEdgeNetworkGatewayAllowedAdvertisement

Creates an allowed advertisement for a virtual edge network gateway.

An allowed advertisement specifies a CIDR block that the virtual edge network gateway is allowed to advertise, and where the CIDR block can be advertised.

Specify one of the following combinations:
+  `IpamPoolId` and exactly one of `Ipv4CidrBlock` or `Ipv6CidrBlock`, to allow a CIDR block from an IPAM pool.
+ Exactly one of `Ipv4NetmaskLength` or `Ipv6NetmaskLength`, without `IpamPoolId` or a CIDR block, to have Amazon allocate a CIDR block of that size for you.

## Request Parameters
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **IpamPoolId**
The ID of the IPAM pool that manages the CIDR block to advertise. If you specify `IpamPoolId`, you must also specify `Ipv4CidrBlock` or `Ipv6CidrBlock`.
Type: String
Required: No

 **Ipv4CidrBlock**
The IPv4 CIDR block that the virtual edge network gateway is allowed to advertise. The CIDR block must be within a CIDR provisioned to the IPAM pool that you specify in `IpamPoolId`, and its prefix length must be /24 or shorter. The CIDR block must not overlap with an existing allowed advertisement from the same IPAM pool in the same Availability Zone.
Type: String
Required: No

 **Ipv4NetmaskLength**
The netmask length of the IPv4 CIDR block for Amazon to allocate. Valid values are from 28 to 30. You can't specify `Ipv4NetmaskLength` with `IpamPoolId` or a CIDR block. When you specify a netmask length, the only supported type is `internet`.
Type: Integer
Required: No

 **Ipv6CidrBlock**
The IPv6 CIDR block that the virtual edge network gateway is allowed to advertise. The CIDR block must be within a CIDR provisioned to the IPAM pool that you specify in `IpamPoolId`, and its prefix length must be /48 or shorter. The CIDR block must not overlap with an existing allowed advertisement from the same IPAM pool in the same Availability Zone.
Type: String
Required: No

 **Ipv6NetmaskLength**
The netmask length of the IPv6 CIDR block for Amazon to allocate. Valid values are from 52 to 64. You can't specify `Ipv6NetmaskLength` with `IpamPoolId` or a CIDR block. When you specify a netmask length, the only supported type is `internet`.
Type: Integer
Required: No

 **Type.N**
The locations where the CIDR block can be advertised. `internet` also includes `aws-global-network`, so you can't specify both.
If you specify a netmask length instead of an IPAM pool and CIDR block, the only supported type is `internet`. The type defaults to `internet` if you omit this parameter. Otherwise, you must specify at least one type.
Type: Array of strings
Valid Values: `internet | aws-global-network`
Required: No

 **VirtualEdgeNetworkGatewayId**
The ID of the virtual edge network gateway.
Type: String
Required: Yes

## Response Elements
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_ResponseElements"></a>

The following elements are returned by the service.

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayAllowedAdvertisement**
Information about the allowed advertisement.
Type: [VirtualEdgeNetworkGatewayAllowedAdvertisement](API_VirtualEdgeNetworkGatewayAllowedAdvertisement.md) object

## Errors
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_Examples"></a>

### Example 1 – Allow a CIDR block from an IPAM pool
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_Example_1"></a>

This example allows the virtual edge network gateway to advertise a CIDR block from an IPAM pool to the internet.

#### Sample Request
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=CreateVirtualEdgeNetworkGatewayAllowedAdvertisement
   &VirtualEdgeNetworkGatewayId=vengw-1234567890abcdef0
   &IpamPoolId=ipam-pool-1234567890abcdef0
   &Ipv4CidrBlock=203.0.113.0/24
   &Type.1=internet
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_Example_1_Response"></a>

```xml
<CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGatewayAllowedAdvertisement>
      <virtualEdgeNetworkGatewayId>vengw-1234567890abcdef0</virtualEdgeNetworkGatewayId>
      <ipamPoolId>ipam-pool-1234567890abcdef0</ipamPoolId>
      <ipv4CidrBlock>203.0.113.0/24</ipv4CidrBlock>
      <ownerId>111122223333</ownerId>
      <state>create-in-progress</state>
      <typeSet>
         <item>internet</item>
      </typeSet>
   </virtualEdgeNetworkGatewayAllowedAdvertisement>
</CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResponse>
```

### Example 2 – Allow an Amazon-allocated CIDR block
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_Example_2"></a>

This example has Amazon allocate a /28 IPv4 CIDR block for the virtual edge network gateway to advertise to the internet. The type defaults to `internet`.

#### Sample Request
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_Example_2_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=CreateVirtualEdgeNetworkGatewayAllowedAdvertisement
   &VirtualEdgeNetworkGatewayId=vengw-1234567890abcdef0
   &Ipv4NetmaskLength=28
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_Example_2_Response"></a>

```xml
<CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGatewayAllowedAdvertisement>
      <virtualEdgeNetworkGatewayId>vengw-1234567890abcdef0</virtualEdgeNetworkGatewayId>
      <ownerId>111122223333</ownerId>
      <state>create-in-progress</state>
      <typeSet>
         <item>internet</item>
      </typeSet>
   </virtualEdgeNetworkGatewayAllowedAdvertisement>
</CreateVirtualEdgeNetworkGatewayAllowedAdvertisementResponse>
```

## See Also
<a name="API_CreateVirtualEdgeNetworkGatewayAllowedAdvertisement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayAllowedAdvertisement)
