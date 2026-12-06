---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVirtualEdgeNetworkGatewayRouteTableFib.html
---

# DescribeVirtualEdgeNetworkGatewayRouteTableFib

Describes the forwarding information base (FIB) of a virtual edge network gateway route table.

The FIB contains the routes that are applied to traffic. For more information about viewing all candidate routes, including routes that are filtered out of the FIB, see [DescribeVirtualEdgeNetworkGatewayRouteTableRib](API_DescribeVirtualEdgeNetworkGatewayRouteTableRib.md).

## Request Parameters
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableFib_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Filter.N**
The filters. The following are the possible values:
+  `ipv4-destination-cidr-block` – The IPv4 destination CIDR block of the route.
+  `ipv6-destination-cidr-block` – The IPv6 destination CIDR block of the route.
+  `mtu` – The maximum transmission unit (MTU) of the route.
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
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableFib_ResponseElements"></a>

The following elements are returned by the service.

 **nextToken**
The token to use to retrieve the next page of results. This value is `null` when there are no more results to return.
Type: String

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayRouteSet**
Information about the routes in the FIB.
Type: Array of [VirtualEdgeNetworkGatewayRouteFibEntry](API_VirtualEdgeNetworkGatewayRouteFibEntry.md) objects

## Errors
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableFib_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableFib_Examples"></a>

### Example – Describe the FIB of a route table
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableFib_Example_1"></a>

This example describes the FIB of the specified route table, with a route learned from a route server peer and a static default route.

#### Sample Request
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableFib_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DescribeVirtualEdgeNetworkGatewayRouteTableFib
   &VirtualEdgeNetworkGatewayRouteTableId=vengw-rtb-1234567890abcdef0
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableFib_Example_1_Response"></a>

```xml
<DescribeVirtualEdgeNetworkGatewayRouteTableFibResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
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
         <mtu>8500</mtu>
      </item>
      <item>
         <ipv4DestinationCidrBlock>0.0.0.0/0</ipv4DestinationCidrBlock>
         <targetType>internet</targetType>
         <mtu>1500</mtu>
      </item>
   </virtualEdgeNetworkGatewayRouteSet>
</DescribeVirtualEdgeNetworkGatewayRouteTableFibResponse>
```

## See Also
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTableFib_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTableFib)
