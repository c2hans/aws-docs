---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVirtualEdgeNetworkGatewayRoutes.html
---

# DescribeVirtualEdgeNetworkGatewayRoutes

Describes the static routes in your virtual edge network gateway route tables.

This operation returns only static routes. For more information about viewing all routes in a route table, including routes learned from route server peers, see [DescribeVirtualEdgeNetworkGatewayRouteTableRib](API_DescribeVirtualEdgeNetworkGatewayRouteTableRib.md).

## Request Parameters
<a name="API_DescribeVirtualEdgeNetworkGatewayRoutes_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Filter.N**
The filters. The following are the possible values:
+  `ipv4-destination-cidr-block` – The IPv4 destination CIDR block of the route.
+  `ipv6-destination-cidr-block` – The IPv6 destination CIDR block of the route.
+  `mtu` – The maximum transmission unit (MTU) of the route (`1500` \| `8500`).
+  `owner-id` – The ID of the AWS account that owns the route.
+  `reachability-scope` – A reachability scope of the route (`internet` \| `aws-global-network`).
+  `route-preference` – The preference used to choose between routes to the same destination, where a lower value wins.
+  `target-type` – The target type of the route (`blackhole` \| `internet` \| `subnet`).
+  `target.ipv4-address` – The IPv4 address of a route target.
+  `target.ipv6-address` – The IPv6 address of a route target.
+  `target.secondary-interface-id` – The ID of the secondary interface of a route target.
+  `target.secondary-subnet-id` – The ID of the secondary subnet of a route target.
+  `target.weight` – The weight of a route target.
+  `virtual-edge-network-gateway-route-table-id` – The ID of the virtual edge network gateway route table.
Type: Array of [Filter](API_Filter.md) objects
Required: No

 **MaxResults**
The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value.
Type: Integer
Valid Range: Minimum value of 5. Maximum value of 1000.
Required: No

 **NextToken**
The token for the next page of results.
Type: String
Required: No

## Response Elements
<a name="API_DescribeVirtualEdgeNetworkGatewayRoutes_ResponseElements"></a>

The following elements are returned by the service.

 **nextToken**
The token to use to retrieve the next page of results. This value is `null` when there are no more results to return.
Type: String

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayRouteSet**
Information about the routes.
Type: Array of [VirtualEdgeNetworkGatewayRoute](API_VirtualEdgeNetworkGatewayRoute.md) objects

## Errors
<a name="API_DescribeVirtualEdgeNetworkGatewayRoutes_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DescribeVirtualEdgeNetworkGatewayRoutes_Examples"></a>

### Example – Describe static routes in a route table
<a name="API_DescribeVirtualEdgeNetworkGatewayRoutes_Example_1"></a>

This example describes the static routes in the specified route table.

#### Sample Request
<a name="API_DescribeVirtualEdgeNetworkGatewayRoutes_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DescribeVirtualEdgeNetworkGatewayRoutes
   &Filter.1.Name=virtual-edge-network-gateway-route-table-id
   &Filter.1.Value.1=vengw-rtb-1234567890abcdef0
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DescribeVirtualEdgeNetworkGatewayRoutes_Example_1_Response"></a>

```xml
<DescribeVirtualEdgeNetworkGatewayRoutesResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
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
</DescribeVirtualEdgeNetworkGatewayRoutesResponse>
```

## See Also
<a name="API_DescribeVirtualEdgeNetworkGatewayRoutes_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRoutes)
