---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVirtualEdgeNetworkGateway.html
---

# CreateVirtualEdgeNetworkGateway

Creates a virtual edge network gateway in a secondary network.

The secondary network must have the network type `virtual-edge`. The virtual edge network gateway is in the same Availability Zone as the secondary network.

## Request Parameters
<a name="API_CreateVirtualEdgeNetworkGateway_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **ClientToken**
Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).
Type: String
Required: No

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **SecondaryNetworkId**
The ID of the secondary network in which to create the virtual edge network gateway.
Type: String
Required: Yes

 **TagSpecification.N**
The tags to assign to the virtual edge network gateway.
Type: Array of [TagSpecification](API_TagSpecification.md) objects
Required: No

## Response Elements
<a name="API_CreateVirtualEdgeNetworkGateway_ResponseElements"></a>

The following elements are returned by the service.

 **clientToken**
Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.
Type: String

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGateway**
Information about the virtual edge network gateway.
Type: [VirtualEdgeNetworkGateway](API_VirtualEdgeNetworkGateway.md) object

## Errors
<a name="API_CreateVirtualEdgeNetworkGateway_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateVirtualEdgeNetworkGateway_Examples"></a>

### Example – Create a virtual edge network gateway in a secondary network
<a name="API_CreateVirtualEdgeNetworkGateway_Example_1"></a>

This example creates a virtual edge network gateway in a secondary network.

#### Sample Request
<a name="API_CreateVirtualEdgeNetworkGateway_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=CreateVirtualEdgeNetworkGateway
   &SecondaryNetworkId=sn-1234567890abcdef0
   &ClientToken=550e8400-e29b-41d4-a716-446655440000
   &TagSpecification.1.ResourceType=virtual-edge-network-gateway
   &TagSpecification.1.Tag.1.Key=Name
   &TagSpecification.1.Tag.1.Value=Prod%20Virtual%20Edge%20Network%20Gateway
   &TagSpecification.1.Tag.2.Key=Environment
   &TagSpecification.1.Tag.2.Value=Production
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateVirtualEdgeNetworkGateway_Example_1_Response"></a>

```xml
<CreateVirtualEdgeNetworkGatewayResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGateway>
      <virtualEdgeNetworkGatewayId>vengw-1234567890abcdef0</virtualEdgeNetworkGatewayId>
      <virtualEdgeNetworkGatewayArn>arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway/vengw-1234567890abcdef0</virtualEdgeNetworkGatewayArn>
      <ownerId>111122223333</ownerId>
      <secondaryNetworkId>sn-1234567890abcdef0</secondaryNetworkId>
      <availabilityZoneId>use1-az1</availabilityZoneId>
      <availabilityZone>us-east-1a</availabilityZone>
      <state>create-in-progress</state>
      <tagSet>
         <item>
            <key>Name</key>
            <value>Prod Virtual Edge Network Gateway</value>
         </item>
         <item>
            <key>Environment</key>
            <value>Production</value>
         </item>
      </tagSet>
   </virtualEdgeNetworkGateway>
   <clientToken>550e8400-e29b-41d4-a716-446655440000</clientToken>
</CreateVirtualEdgeNetworkGatewayResponse>
```

## See Also
<a name="API_CreateVirtualEdgeNetworkGateway_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGateway)
