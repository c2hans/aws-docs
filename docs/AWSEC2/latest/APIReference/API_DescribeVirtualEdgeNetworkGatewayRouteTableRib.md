---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVirtualEdgeNetworkGatewayRouteTableRib.html
---

# DescribeVirtualEdgeNetworkGatewayRouteTableRib

Describes the routing information base (RIB) of a virtual edge network gateway route table.

The RIB contains all candidate routes for the route table, including static routes and routes learned from route server peers. For each route, `filtered` indicates whether the route is filtered out of the forwarding information base (FIB), and `filteredReason` indicates why. To view only the routes that are applied to traffic, use [DescribeVirtualEdgeNetworkGatewayRouteTableFib](API_DescribeVirtualEdgeNetworkGatewayRouteTableFib.md).

## Request Parameters
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableRib_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Filter.N**
The filters. The following are the possible values:
+  `announcement-target` – The highest target to which the route is announced (`local` \| `aws-global-network` \| `internet`).
+  `border-scope` – The border scope of the route (`region` \| `continental` \| `global`).
+  `filtered` – Indicates whether the route is filtered out of the FIB (`true` \| `false`).
+  `filtered-reason` – The reason that the route is filtered out of the FIB (`another-route-preferred` \| `bogon-or-martian` \| `dampened` \| `internal-error` \| `invalid-prepend-value` \| `invalid-scope-community-value` \| `prefix-length-exceeded` \| `prefix-limit-exceeded` \| `prefix-not-allowed` \| `private-prefix-requires-community` \| `route-propagation-disabled` \| `transit-violation`).
+  `internet-scope` – The internet scope of the route (`city`).
+  `ipv4-destination-cidr-block` – The IPv4 destination CIDR block of the route.
+  `ipv6-destination-cidr-block` – The IPv6 destination CIDR block of the route.
+  `mtu` – The maximum transmission unit (MTU) of the route.
+  `origin` – The origin of the route (`create-virtual-edge-network-gateway-route` \| `route-server-peer-endpoint-1` \| `route-server-peer-endpoint-2`).
+  `prepend-count` – The number of AS path prepends for the route.
+  `route-preference` – The preference used to choose between routes to the same destination, where a lower value wins.
+  `status` – The status of the route (`active` \| `mismatch`).
+  `target-type` – The target type of the route (`blackhole` \| `internet` \| `subnet`).
+  `target.ipv4-address` – The IPv4 address of a route target.
+  `target.ipv6-address` – The IPv6 address of a route target.
+  `target.secondary-interface-id` – The ID of the secondary interface of a route target.
+  `target.secondary-subnet-id` – The ID of the secondary subnet of a route target.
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

 **VirtualEdgeNetworkGatewayRouteTableId**
The ID of the virtual edge network gateway route table.
Type: String
Required: Yes

## Response Elements
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableRib_ResponseElements"></a>

The following elements are returned by the service.

 **nextToken**
The token to use to retrieve the next page of results. This value is `null` when there are no more results to return.
Type: String

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayRouteSet**
Information about the routes in the RIB.
Type: Array of [VirtualEdgeNetworkGatewayRouteRibEntry](API_VirtualEdgeNetworkGatewayRouteRibEntry.md) objects

## Errors
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableRib_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableRib_Examples"></a>

### Example – Describe the RIB of a route table
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableRib_Example_1"></a>

This example describes the RIB of the specified route table. It contains a route learned from a route server peer and announced to the AWS global network, plus a static default route.

#### Sample Request
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableRib_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DescribeVirtualEdgeNetworkGatewayRouteTableRib
   &VirtualEdgeNetworkGatewayRouteTableId=vengw-rtb-1234567890abcdef0
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableRib_Example_1_Response"></a>

```xml
<DescribeVirtualEdgeNetworkGatewayRouteTableRibResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGatewayRouteSet>
      <item>
         <ipv4DestinationCidrBlock>203.0.113.128/25</ipv4DestinationCidrBlock>
         <targetType>subnet</targetType>
         <targetSet>
            <item>
               <ipv4Address>10.0.0.10</ipv4Address>
               <weight>1</weight>
            </item>
         </targetSet>
         <announcementTarget>aws-global-network</announcementTarget>
         <borderScope>region</borderScope>
         <prependCount>1</prependCount>
         <routePreference>100</routePreference>
         <origin>route-server-peer-endpoint-1</origin>
         <status>active</status>
         <asPathLength>1</asPathLength>
         <med>0</med>
         <localPref>100</localPref>
         <mtu>8500</mtu>
         <filtered>false</filtered>
      </item>
      <item>
         <ipv4DestinationCidrBlock>0.0.0.0/0</ipv4DestinationCidrBlock>
         <targetType>internet</targetType>
         <routePreference>1</routePreference>
         <origin>create-virtual-edge-network-gateway-route</origin>
         <mtu>1500</mtu>
         <filtered>false</filtered>
      </item>
   </virtualEdgeNetworkGatewayRouteSet>
</DescribeVirtualEdgeNetworkGatewayRouteTableRibResponse>
```

## See Also
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableRib_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableRib)
