---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements.html
---

# DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements

Describes the allowed advertisements for your virtual edge network gateways.

## Request Parameters
<a name="API_DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Filter.N**
The filters. The following are the possible values:
+  `ipam-pool-id` – The ID of the IPAM pool.
+  `ipv4-cidr-block` – The IPv4 CIDR block of the allowed advertisement.
+  `ipv6-cidr-block` – The IPv6 CIDR block of the allowed advertisement.
+  `owner-id` – The ID of the AWS account that owns the allowed advertisement.
+  `state` – The state of the allowed advertisement (`create-in-progress` \| `create-complete` \| `create-failed` \| `delete-in-progress` \| `delete-complete` \| `delete-failed`).
+  `types` – A location where the CIDR block can be advertised (`internet` \| `aws-global-network`).
+  `virtual-edge-network-gateway-id` – The ID of the virtual edge network gateway.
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
<a name="API_DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements_ResponseElements"></a>

The following elements are returned by the service.

 **nextToken**
The token to use to retrieve the next page of results. This value is `null` when there are no more results to return.
Type: String

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayAllowedAdvertisementSet**
Information about the allowed advertisements.
Type: Array of [VirtualEdgeNetworkGatewayAllowedAdvertisement](API_VirtualEdgeNetworkGatewayAllowedAdvertisement.md) objects

## Errors
<a name="API_DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements_Examples"></a>

### Example – Describe allowed advertisements
<a name="API_DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements_Example_1"></a>

This example describes the allowed advertisements for the specified virtual edge network gateway.

#### Sample Request
<a name="API_DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements
   &Filter.1.Name=virtual-edge-network-gateway-id
   &Filter.1.Value.1=vengw-1234567890abcdef0
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements_Example_1_Response"></a>

```xml
<DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGatewayAllowedAdvertisementSet>
      <item>
         <virtualEdgeNetworkGatewayId>vengw-1234567890abcdef0</virtualEdgeNetworkGatewayId>
         <ipamPoolId>ipam-pool-1234567890abcdef0</ipamPoolId>
         <ipv4CidrBlock>203.0.113.0/24</ipv4CidrBlock>
         <ownerId>111122223333</ownerId>
         <state>create-complete</state>
         <typeSet>
            <item>internet</item>
         </typeSet>
      </item>
      <item>
         <virtualEdgeNetworkGatewayId>vengw-1234567890abcdef0</virtualEdgeNetworkGatewayId>
         <ipv4CidrBlock>198.51.100.16/28</ipv4CidrBlock>
         <ownerId>111122223333</ownerId>
         <state>create-complete</state>
         <typeSet>
            <item>internet</item>
         </typeSet>
      </item>
   </virtualEdgeNetworkGatewayAllowedAdvertisementSet>
</DescribeVirtualEdgeNetworkGatewayAllowedAdvertisementsResponse>
```

## See Also
<a name="API_DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DescribeVirtualEdgeNetworkGatewayAllowedAdvertisements)
