---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVirtualEdgeNetworkGatewayRouteTableAssociation.html
---

# CreateVirtualEdgeNetworkGatewayRouteTableAssociation

Associates a virtual edge network gateway route table with a secondary subnet.

The secondary subnet must be in the same secondary network as the route table. The address family of the route table must match the address family of the secondary subnet CIDR block.

## Request Parameters
<a name="API_CreateVirtualEdgeNetworkGatewayRouteTableAssociation_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **BgpOptions**
The BGP options for routes advertised by route server peers in the secondary subnet.
Type: [VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest](API_VirtualEdgeNetworkGatewayRouteTableAssociationBgpOptionsRequest.md) object
Required: No

 **ClientToken**
Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).
Type: String
Required: No

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **SecondarySubnetId**
The ID of the secondary subnet.
Type: String
Required: Yes

 **TagSpecification.N**
The tags to assign to the virtual edge network gateway route table association.
Type: Array of [TagSpecification](API_TagSpecification.md) objects
Required: No

 **VirtualEdgeNetworkGatewayRouteTableId**
The ID of the virtual edge network gateway route table.
Type: String
Required: Yes

## Response Elements
<a name="API_CreateVirtualEdgeNetworkGatewayRouteTableAssociation_ResponseElements"></a>

The following elements are returned by the service.

 **clientToken**
Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.
Type: String

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayRouteTableAssociation**
Information about the virtual edge network gateway route table association.
Type: [VirtualEdgeNetworkGatewayRouteTableAssociation](API_VirtualEdgeNetworkGatewayRouteTableAssociation.md) object

## Errors
<a name="API_CreateVirtualEdgeNetworkGatewayRouteTableAssociation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateVirtualEdgeNetworkGatewayRouteTableAssociation_Examples"></a>

### Example – Associate a route table with a secondary subnet
<a name="API_CreateVirtualEdgeNetworkGatewayRouteTableAssociation_Example_1"></a>

This example associates a route table with a secondary subnet, with route propagation enabled and a maximum prefix length of /28.

#### Sample Request
<a name="API_CreateVirtualEdgeNetworkGatewayRouteTableAssociation_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=CreateVirtualEdgeNetworkGatewayRouteTableAssociation
   &VirtualEdgeNetworkGatewayRouteTableId=vengw-rtb-1234567890abcdef0
   &SecondarySubnetId=ss-1234567890abcdef0
   &BgpOptions.RoutePropagationEnabled=true
   &BgpOptions.RouteFilter.MaxPrefixLength=28
   &ClientToken=550e8400-e29b-41d4-a716-446655440000
   &TagSpecification.1.ResourceType=virtual-edge-network-gateway-route-table-association
   &TagSpecification.1.Tag.1.Key=Name
   &TagSpecification.1.Tag.1.Value=Prod%20Route%20Table%20Association
   &TagSpecification.1.Tag.2.Key=Environment
   &TagSpecification.1.Tag.2.Value=Production
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateVirtualEdgeNetworkGatewayRouteTableAssociation_Example_1_Response"></a>

```xml
<CreateVirtualEdgeNetworkGatewayRouteTableAssociationResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGatewayRouteTableAssociation>
      <virtualEdgeNetworkGatewayRouteTableAssociationId>vengw-rtb-assoc-1234567890abcdef0</virtualEdgeNetworkGatewayRouteTableAssociationId>
      <virtualEdgeNetworkGatewayRouteTableAssociationArn>arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway-route-table-association/vengw-rtb-assoc-1234567890abcdef0</virtualEdgeNetworkGatewayRouteTableAssociationArn>
      <virtualEdgeNetworkGatewayRouteTableId>vengw-rtb-1234567890abcdef0</virtualEdgeNetworkGatewayRouteTableId>
      <secondarySubnetId>ss-1234567890abcdef0</secondarySubnetId>
      <ownerId>111122223333</ownerId>
      <availabilityZoneId>use1-az1</availabilityZoneId>
      <availabilityZone>us-east-1a</availabilityZone>
      <bgpOptions>
         <routePropagationEnabled>true</routePropagationEnabled>
         <routeFilter>
            <maxPrefixLength>28</maxPrefixLength>
         </routeFilter>
      </bgpOptions>
      <state>create-in-progress</state>
      <tagSet>
         <item>
            <key>Name</key>
            <value>Prod Route Table Association</value>
         </item>
         <item>
            <key>Environment</key>
            <value>Production</value>
         </item>
      </tagSet>
   </virtualEdgeNetworkGatewayRouteTableAssociation>
   <clientToken>550e8400-e29b-41d4-a716-446655440000</clientToken>
</CreateVirtualEdgeNetworkGatewayRouteTableAssociationResponse>
```

## See Also
<a name="API_CreateVirtualEdgeNetworkGatewayRouteTableAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRouteTableAssociation)
