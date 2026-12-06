---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteVirtualEdgeNetworkGatewayRoutes.html
---

# DeleteVirtualEdgeNetworkGatewayRoutes

Deletes one or more static routes from a virtual edge network gateway route table.

You identify each route by its destination CIDR block. Route deletions are atomic: either all of the specified routes are deleted or none of them are.

## Request Parameters
<a name="API_DeleteVirtualEdgeNetworkGatewayRoutes_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Ipv4DestinationCidrBlock.N**
The IPv4 destination CIDR blocks of the routes to delete. You must specify either `Ipv4DestinationCidrBlocks` or `Ipv6DestinationCidrBlocks`, but not both.
Type: Array of strings
Required: No

 **Ipv6DestinationCidrBlock.N**
The IPv6 destination CIDR blocks of the routes to delete. You must specify either `Ipv4DestinationCidrBlocks` or `Ipv6DestinationCidrBlocks`, but not both.
Type: Array of strings
Required: No

 **VirtualEdgeNetworkGatewayRouteTableId**
The ID of the virtual edge network gateway route table.
Type: String
Required: Yes

## Response Elements
<a name="API_DeleteVirtualEdgeNetworkGatewayRoutes_ResponseElements"></a>

The following elements are returned by the service.

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayRouteSet**
Information about the routes that were deleted.
Type: Array of [VirtualEdgeNetworkGatewayRoute](API_VirtualEdgeNetworkGatewayRoute.md) objects

## Errors
<a name="API_DeleteVirtualEdgeNetworkGatewayRoutes_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DeleteVirtualEdgeNetworkGatewayRoutes_Examples"></a>

### Example – Delete the default route from a route table
<a name="API_DeleteVirtualEdgeNetworkGatewayRoutes_Example_1"></a>

This example deletes the default route from a route table.

#### Sample Request
<a name="API_DeleteVirtualEdgeNetworkGatewayRoutes_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DeleteVirtualEdgeNetworkGatewayRoutes
   &VirtualEdgeNetworkGatewayRouteTableId=vengw-rtb-1234567890abcdef0
   &Ipv4DestinationCidrBlock.1=0.0.0.0/0
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DeleteVirtualEdgeNetworkGatewayRoutes_Example_1_Response"></a>

```xml
<DeleteVirtualEdgeNetworkGatewayRoutesResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGatewayRouteSet>
      <item>
         <virtualEdgeNetworkGatewayRouteTableId>vengw-rtb-1234567890abcdef0</virtualEdgeNetworkGatewayRouteTableId>
         <ipv4DestinationCidrBlock>0.0.0.0/0</ipv4DestinationCidrBlock>
         <targetType>internet</targetType>
         <routePreference>1</routePreference>
         <mtu>1500</mtu>
         <ownerId>111122223333</ownerId>
      </item>
   </virtualEdgeNetworkGatewayRouteSet>
</DeleteVirtualEdgeNetworkGatewayRoutesResponse>
```

## See Also
<a name="API_DeleteVirtualEdgeNetworkGatewayRoutes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayRoutes)
