---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement.html
---

# DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement

Deletes an allowed advertisement from a virtual edge network gateway.

An allowed advertisement is identified by the ID of the virtual edge network gateway and its CIDR block.

An allowed advertisement must not be used by a secondary subnet, and must not cover an advertised route, prior to deletion.

## Request Parameters
<a name="API_DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Ipv4CidrBlock**
The IPv4 CIDR block of the allowed advertisement. You must specify either `Ipv4CidrBlock` or `Ipv6CidrBlock`, but not both.
Type: String
Required: No

 **Ipv6CidrBlock**
The IPv6 CIDR block of the allowed advertisement. You must specify either `Ipv4CidrBlock` or `Ipv6CidrBlock`, but not both.
Type: String
Required: No

 **VirtualEdgeNetworkGatewayId**
The ID of the virtual edge network gateway.
Type: String
Required: Yes

## Response Elements
<a name="API_DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement_ResponseElements"></a>

The following elements are returned by the service.

 **requestId**
The ID of the request.
Type: String

 **virtualEdgeNetworkGatewayAllowedAdvertisement**
Information about the allowed advertisement.
Type: [VirtualEdgeNetworkGatewayAllowedAdvertisement](API_VirtualEdgeNetworkGatewayAllowedAdvertisement.md) object

## Errors
<a name="API_DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement_Examples"></a>

### Example – Delete an allowed advertisement
<a name="API_DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement_Example_1"></a>

This example deletes the allowed advertisement for a CIDR block from a virtual edge network gateway.

#### Sample Request
<a name="API_DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement
   &VirtualEdgeNetworkGatewayId=vengw-1234567890abcdef0
   &Ipv4CidrBlock=203.0.113.0/24
   &AUTHPARAMS
```

#### Sample Response
<a name="API_DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement_Example_1_Response"></a>

```xml
<DeleteVirtualEdgeNetworkGatewayAllowedAdvertisementResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <virtualEdgeNetworkGatewayAllowedAdvertisement>
      <virtualEdgeNetworkGatewayId>vengw-1234567890abcdef0</virtualEdgeNetworkGatewayId>
      <ipamPoolId>ipam-pool-1234567890abcdef0</ipamPoolId>
      <ipv4CidrBlock>203.0.113.0/24</ipv4CidrBlock>
      <ownerId>111122223333</ownerId>
      <state>delete-in-progress</state>
      <typeSet>
         <item>internet</item>
      </typeSet>
   </virtualEdgeNetworkGatewayAllowedAdvertisement>
</DeleteVirtualEdgeNetworkGatewayAllowedAdvertisementResponse>
```

## See Also
<a name="API_DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/DeleteVirtualEdgeNetworkGatewayAllowedAdvertisement)
