---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateSecondaryNetwork.html
---

# CreateSecondaryNetwork

Creates a secondary network.

## Request Parameters
<a name="API_CreateSecondaryNetwork_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **AvailabilityZone**
The Availability Zone or Local Zone where you run the secondary network. You must specify either `AvailabilityZone` or `AvailabilityZoneId`, but not both. Supported only for `virtual-edge` secondary networks.
Type: String
Required: No

 **AvailabilityZoneId**
The ID of the Availability Zone or Local Zone where you run the secondary network. You must specify either `AvailabilityZone` or `AvailabilityZoneId`, but not both. This option is preferred over `AvailabilityZone` because it provides a consistent identifier across AWS accounts. Supported only for `virtual-edge` secondary networks.
Type: String
Required: No

 **ClientToken**
Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).
Type: String
Required: No

 **DefaultNativeVlan**
The default native VLAN ID for the secondary network. Secondary subnets that you create in the secondary network use this VLAN. Valid values are from 1 to 4094. The default is 1. Supported only for `virtual-edge` secondary networks.
Type: Integer
Required: No

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Ipv4CidrBlock**
The IPv4 CIDR block for the secondary network. The allowed size for the CIDR block is between /28 netmask (16 IP addresses) and /12 netmask (1,048,576 IP addresses). Required for `rdma` secondary networks, and not supported for `virtual-edge` secondary networks.
Type: String
Required: No

 **NetworkType**
The type of secondary network. To create a virtual edge network, specify `virtual-edge`.
Type: String
Valid Values: `rdma | virtual-edge`
Required: Yes

 **TagSpecification.N**
The tags to assign to the secondary network.
Type: Array of [TagSpecification](API_TagSpecification.md) objects
Required: No

 **VlanMode**
The VLAN mode of the secondary network. Required for `virtual-edge` secondary networks, and not supported for `rdma` secondary networks.
Type: String
Valid Values: `access`
Required: No

## Response Elements
<a name="API_CreateSecondaryNetwork_ResponseElements"></a>

The following elements are returned by the service.

 **clientToken**
Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.
Type: String

 **requestId**
The ID of the request.
Type: String

 **secondaryNetwork**
Information about the secondary network.
Type: [SecondaryNetwork](API_SecondaryNetwork.md) object

## Errors
<a name="API_CreateSecondaryNetwork_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateSecondaryNetwork_Examples"></a>

### Example – Create an rdma secondary network
<a name="API_CreateSecondaryNetwork_Example_1"></a>

This example creates an `rdma` secondary network with a /16 CIDR block.

#### Sample Request
<a name="API_CreateSecondaryNetwork_Example_1_Request"></a>

```
https://ec2.us-east-2.amazonaws.com/?Action=CreateSecondaryNetwork
   &Ipv4CidrBlock=10.0.0.0/16
   &NetworkType=rdma
   &ClientToken=550e8400-e29b-41d4-a716-446655440000
   &TagSpecification.1.ResourceType=secondary-network
   &TagSpecification.1.Tag.1.Key=Name
   &TagSpecification.1.Tag.1.Value=Prod%20Secondary%20Network
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateSecondaryNetwork_Example_1_Response"></a>

```xml
<CreateSecondaryNetworkResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <secondaryNetwork>
      <secondaryNetworkId>sn-1234567890abcdef0</secondaryNetworkId>
      <secondaryNetworkArn>arn:aws:ec2:us-east-2:111122223333:secondary-network/sn-1234567890abcdef0</secondaryNetworkArn>
      <ownerId>111122223333</ownerId>
      <type>rdma</type>
      <state>create-in-progress</state>
      <ipv4CidrBlockAssociationSet>
         <item>
            <associationId>sn-cidr-assoc-1234567890abcdef01</associationId>
            <cidrBlock>10.0.0.0/16</cidrBlock>
            <state>associating</state>
         </item>
      </ipv4CidrBlockAssociationSet>
      <tagSet>
         <item>
            <key>Name</key>
            <value>Prod Secondary Network</value>
         </item>
      </tagSet>
   </secondaryNetwork>
   <clientToken>550e8400-e29b-41d4-a716-446655440000</clientToken>
</CreateSecondaryNetworkResponse>
```

## See Also
<a name="API_CreateSecondaryNetwork_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateSecondaryNetwork)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateSecondaryNetwork)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateSecondaryNetwork)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateSecondaryNetwork)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateSecondaryNetwork)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateSecondaryNetwork)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateSecondaryNetwork)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateSecondaryNetwork)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateSecondaryNetwork)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateSecondaryNetwork)
