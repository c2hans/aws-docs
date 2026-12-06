---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateSecondarySubnet.html
---

# CreateSecondarySubnet

Creates a secondary subnet in a secondary network.

A secondary subnet CIDR block must not overlap with the CIDR block of an existing secondary subnet in the secondary network. After you create a secondary subnet, you can't change its CIDR block.

For an IPv4 CIDR block, the allowed size is between /28 netmask and /12 netmask. For an IPv6 CIDR block, the allowed size is between /44 netmask and /64 netmask. AWS reserves IP addresses in each secondary subnet for internal use. In an `rdma` secondary subnet, AWS reserves the first four IP addresses and the last IP address. In a `virtual-edge` secondary subnet, AWS reserves the first five IP addresses and the last IP address.

## Request Parameters
<a name="API_CreateSecondarySubnet_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **AvailabilityZone**
The Availability Zone for the secondary subnet. You must specify either `AvailabilityZone` or `AvailabilityZoneId`, but not both. For a secondary subnet in a `virtual-edge` secondary network, specify the Availability Zone that you specified when you created the secondary network.
Type: String
Required: No

 **AvailabilityZoneId**
The ID of the Availability Zone for the secondary subnet. You must specify either `AvailabilityZone` or `AvailabilityZoneId`, but not both. For a secondary subnet in a `virtual-edge` secondary network, specify the Availability Zone that you specified when you created the secondary network. This option is preferred over `AvailabilityZone` because it provides a consistent identifier across AWS accounts.
Type: String
Required: No

 **ClientToken**
Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).
Type: String
Required: No

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Ipv4CidrBlock**
The IPv4 CIDR block for the secondary subnet. The allowed size for the CIDR block is between /28 netmask and /12 netmask.
Type: String
Required: No

 **Ipv6CidrBlock**
The IPv6 CIDR block for the secondary subnet. The CIDR block size must be between /44 and /64. Supported only for `virtual-edge` secondary networks.
Type: String
Required: No

 **SecondaryNetworkId**
The ID of the secondary network in which to create the secondary subnet.
Type: String
Required: Yes

 **TagSpecification.N**
The tags to assign to the secondary subnet.
Type: Array of [TagSpecification](API_TagSpecification.md) objects
Required: No

## Response Elements
<a name="API_CreateSecondarySubnet_ResponseElements"></a>

The following elements are returned by the service.

 **clientToken**
Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.
Type: String

 **requestId**
The ID of the request.
Type: String

 **secondarySubnet**
Information about the secondary subnet.
Type: [SecondarySubnet](API_SecondarySubnet.md) object

## Errors
<a name="API_CreateSecondarySubnet_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateSecondarySubnet_Examples"></a>

### Example – Create a secondary subnet
<a name="API_CreateSecondarySubnet_Example_1"></a>

This example creates a secondary subnet with a /24 CIDR block in the specified secondary network and Availability Zone.

#### Sample Request
<a name="API_CreateSecondarySubnet_Example_1_Request"></a>

```
https://ec2.us-east-2.amazonaws.com/?Action=CreateSecondarySubnet
   &SecondaryNetworkId=sn-1234567890abcdef0
   &Ipv4CidrBlock=10.0.0.0/24
   &AvailabilityZoneId=use2-az1
   &ClientToken=550e8400-e29b-41d4-a716-446655440000
   &TagSpecification.1.ResourceType=secondary-subnet
   &TagSpecification.1.Tag.1.Key=Name
   &TagSpecification.1.Tag.1.Value=Prod%20Secondary%20Subnet
   &TagSpecification.1.Tag.2.Key=Environment
   &TagSpecification.1.Tag.2.Value=Production
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateSecondarySubnet_Example_1_Response"></a>

```xml
<CreateSecondarySubnetResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <secondarySubnet>
      <secondarySubnetId>ss-1234567890abcdef0</secondarySubnetId>
      <secondarySubnetArn>arn:aws:ec2:us-east-2:111122223333:secondary-subnet/ss-1234567890abcdef0</secondarySubnetArn>
      <secondaryNetworkId>sn-1234567890abcdef0</secondaryNetworkId>
      <secondaryNetworkType>rdma</secondaryNetworkType>
      <ownerId>111122223333</ownerId>
      <availabilityZoneId>use2-az1</availabilityZoneId>
      <availabilityZone>us-east-2a</availabilityZone>
      <ipv4CidrBlockAssociationSet>
         <item>
            <associationId>ss-cidr-assoc-1234567890abcdef01</associationId>
            <cidrBlock>10.0.0.0/24</cidrBlock>
            <state>associating</state>
         </item>
      </ipv4CidrBlockAssociationSet>
      <state>create-in-progress</state>
      <tagSet>
         <item>
            <key>Name</key>
            <value>Prod Secondary Subnet</value>
         </item>
         <item>
            <key>Environment</key>
            <value>Production</value>
         </item>
      </tagSet>
   </secondarySubnet>
   <clientToken>550e8400-e29b-41d4-a716-446655440000</clientToken>
</CreateSecondarySubnetResponse>
```

## See Also
<a name="API_CreateSecondarySubnet_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateSecondarySubnet)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateSecondarySubnet)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateSecondarySubnet)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateSecondarySubnet)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateSecondarySubnet)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateSecondarySubnet)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateSecondarySubnet)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateSecondarySubnet)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateSecondarySubnet)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateSecondarySubnet)
