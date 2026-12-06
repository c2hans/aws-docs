---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVirtualEdgeNetworkGatewayRoutes.html
---

# CreateVirtualEdgeNetworkGatewayRoutes

Creates one or more static routes in a virtual edge network gateway route table.

The request creates all of the specified routes or none of them. Each destination CIDR block must be unique in the request and must not already exist in the route table.

## Request Parameters
<a name="API_CreateVirtualEdgeNetworkGatewayRoutes_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Route.N**
The routes to create.
Type: Array of [VirtualEdgeNetworkGatewayRouteRequest](API_VirtualEdgeNetworkGatewayRouteRequest.md) objects
Required: Yes

 **VirtualEdgeNetworkGatewayRouteTableId**
The ID of the virtual edge network gateway route table.
Type: String
Required: Yes

## Response Elements
<a name="API_CreateVirtualEdgeNetworkGatewayRoutes_ResponseElements"></a>

The following elements are returned by the service.

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayRouteSet**
Information about the routes that were created.
Type: Array of [VirtualEdgeNetworkGatewayRoute](API_VirtualEdgeNetworkGatewayRoute.md) objects

## Errors
<a name="API_CreateVirtualEdgeNetworkGatewayRoutes_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateVirtualEdgeNetworkGatewayRoutes_Examples"></a>

### Example – Create two routes in a route table
<a name="API_CreateVirtualEdgeNetworkGatewayRoutes_Example_1"></a>

This example creates two routes in a route table. The first sends a public prefix to a secondary interface and announces it to the internet. The second is a default route to the internet.

#### Sample Request
<a name="API_CreateVirtualEdgeNetworkGatewayRoutes_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=CreateVirtualEdgeNetworkGatewayRoutes
   &VirtualEdgeNetworkGatewayRouteTableId=vengw-rtb-1234567890abcdef0
   &Route.1.Ipv4DestinationCidrBlock=203.0.113.0/24
   &Route.1.TargetType=subnet
   &Route.1.Target.1.SecondaryInterfaceId=si-1234567890abcdef0
   &Route.1.Target.1.Weight=1
   &Route.1.ReachabilityScope.1=internet
   &Route.2.Ipv4DestinationCidrBlock=0.0.0.0/0
   &Route.2.TargetType=internet
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateVirtualEdgeNetworkGatewayRoutes_Example_1_Response"></a>

```xml
<CreateVirtualEdgeNetworkGatewayRoutesResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGatewayRouteSet>
      <item>
         <virtualEdgeNetworkGatewayRouteTableId>vengw-rtb-1234567890abcdef0</virtualEdgeNetworkGatewayRouteTableId>
         <ipv4DestinationCidrBlock>203.0.113.0/24</ipv4DestinationCidrBlock>
         <targetType>subnet</targetType>
         <targetSet>
            <item>
               <secondaryInterfaceId>si-1234567890abcdef0</secondaryInterfaceId>
               <weight>1</weight>
            </item>
         </targetSet>
         <reachabilityScopeSet>
            <item>internet</item>
         </reachabilityScopeSet>
         <routePreference>1</routePreference>
         <mtu>8500</mtu>
         <ownerId>111122223333</ownerId>
      </item>
      <item>
         <virtualEdgeNetworkGatewayRouteTableId>vengw-rtb-1234567890abcdef0</virtualEdgeNetworkGatewayRouteTableId>
         <ipv4DestinationCidrBlock>0.0.0.0/0</ipv4DestinationCidrBlock>
         <targetType>internet</targetType>
         <routePreference>1</routePreference>
         <mtu>1500</mtu>
         <ownerId>111122223333</ownerId>
      </item>
   </virtualEdgeNetworkGatewayRouteSet>
</CreateVirtualEdgeNetworkGatewayRoutesResponse>
```

## See Also
<a name="API_CreateVirtualEdgeNetworkGatewayRoutes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateVirtualEdgeNetworkGatewayRoutes)
