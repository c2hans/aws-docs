---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVirtualEdgeNetworkGatewayRouteTables.html
---

# DescribeVirtualEdgeNetworkGatewayRouteTables

Describes one or more virtual edge network gateway route tables.

To view the routes in a route table, use [DescribeVirtualEdgeNetworkGatewayRoutes](API_DescribeVirtualEdgeNetworkGatewayRoutes.md), [DescribeVirtualEdgeNetworkGatewayRouteTableRib](API_DescribeVirtualEdgeNetworkGatewayRouteTableRib.md), or [DescribeVirtualEdgeNetworkGatewayRouteTableFib](API_DescribeVirtualEdgeNetworkGatewayRouteTableFib.md).

## Request Parameters
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Filter.N**
The filters. The following are the possible values:
+  `owner-id` – The ID of the AWS account that owns the route table.
+  `state` – The state of the route table (`create-in-progress` \| `create-complete` \| `create-failed` \| `update-in-progress` \| `update-complete` \| `update-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).
+  `tag`:<key> - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key `Owner` and the value `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.
+  `tag-key` – The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.
+  `virtual-edge-network-gateway-id` – The ID of the virtual edge network gateway.
+  `virtual-edge-network-gateway-route-table-arn` – The ARN of the route table.
+  `virtual-edge-network-gateway-route-table-id` – The ID of the route table.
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

 **VirtualEdgeNetworkGatewayRouteTableId.N**
The IDs of the virtual edge network gateway route tables.
Type: Array of strings
Required: No

## Response Elements
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_ResponseElements"></a>

The following elements are returned by the service.

 **nextToken**
The token to use to retrieve the next page of results. This value is `null` when there are no more results to return.
Type: String

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayRouteTableSet**
Information about the virtual edge network gateway route tables.
Type: Array of [VirtualEdgeNetworkGatewayRouteTable](API_VirtualEdgeNetworkGatewayRouteTable.md) objects

## Errors
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_Examples"></a>

### Example 1 – Describe specific route tables
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_Example_1"></a>

This example describes the specified route tables.

#### Sample Request
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DescribeVirtualEdgeNetworkGatewayRouteTables
   &VirtualEdgeNetworkGatewayRouteTableId.1=vengw-rtb-1234567890abcdef0
   &VirtualEdgeNetworkGatewayRouteTableId.2=vengw-rtb-1234567890abcdef1
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_Example_1_Response"></a>

```xml
<DescribeVirtualEdgeNetworkGatewayRouteTablesResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGatewayRouteTableSet>
      <item>
         <virtualEdgeNetworkGatewayRouteTableId>vengw-rtb-1234567890abcdef0</virtualEdgeNetworkGatewayRouteTableId>
         <virtualEdgeNetworkGatewayRouteTableArn>arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway-route-table/vengw-rtb-1234567890abcdef0</virtualEdgeNetworkGatewayRouteTableArn>
         <virtualEdgeNetworkGatewayId>vengw-1234567890abcdef0</virtualEdgeNetworkGatewayId>
         <ownerId>111122223333</ownerId>
         <addressType>ipv4</addressType>
         <availabilityZoneId>use1-az1</availabilityZoneId>
         <availabilityZone>us-east-1a</availabilityZone>
         <state>create-complete</state>
         <tagSet>
            <item>
               <key>Name</key>
               <value>Prod Route Table</value>
            </item>
         </tagSet>
      </item>
      <item>
         <virtualEdgeNetworkGatewayRouteTableId>vengw-rtb-1234567890abcdef1</virtualEdgeNetworkGatewayRouteTableId>
         <virtualEdgeNetworkGatewayRouteTableArn>arn:aws:ec2:us-east-1:111122223333:virtual-edge-network-gateway-route-table/vengw-rtb-1234567890abcdef1</virtualEdgeNetworkGatewayRouteTableArn>
         <virtualEdgeNetworkGatewayId>vengw-1234567890abcdef0</virtualEdgeNetworkGatewayId>
         <ownerId>111122223333</ownerId>
         <addressType>ipv4</addressType>
         <availabilityZoneId>use1-az1</availabilityZoneId>
         <availabilityZone>us-east-1a</availabilityZone>
         <state>create-complete</state>
         <tagSet>
            <item>
               <key>Name</key>
               <value>Dev Route Table</value>
            </item>
         </tagSet>
      </item>
   </virtualEdgeNetworkGatewayRouteTableSet>
</DescribeVirtualEdgeNetworkGatewayRouteTablesResponse>
```

### Example 2 – Describe route tables using filters
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_Example_2"></a>

This example uses filters to describe any route table you own that has a tag with the key Environment and the value Production and whose state is create-complete.

#### Sample Request
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_Example_2_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DescribeVirtualEdgeNetworkGatewayRouteTables
   &Filter.1.Name=tag:Environment
   &Filter.1.Value.1=Production
   &Filter.2.Name=state
   &Filter.2.Value.1=create-complete
   &AUTHPARAMS
```

## See Also
<a name="API_DescribeVirtualEdgeNetworkGatewayRouteTables_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayRouteTables)
