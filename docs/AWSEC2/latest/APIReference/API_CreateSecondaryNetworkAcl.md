---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateSecondaryNetworkAcl.html
---

# CreateSecondaryNetworkAcl

Creates a secondary network ACL in a secondary network.

A secondary network ACL provides stateless filtering of inbound and outbound traffic for the secondary subnets that it is associated with.

A secondary network ACL doesn't filter traffic between instances in the same secondary subnet. Traffic that matches no entry is denied. This operation is supported only for `virtual-edge` secondary networks.

## Request Parameters
<a name="API_CreateSecondaryNetworkAcl_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **AddressType**
The address family of the secondary network ACL.
Type: String
Valid Values: `ipv4 | ipv6`
Required: No

 **ClientToken**
Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).
Type: String
Required: No

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **SecondaryNetworkId**
The ID of the secondary network in which to create the secondary network ACL.
Type: String
Required: Yes

 **TagSpecification.N**
The tags to assign to the secondary network ACL.
Type: Array of [TagSpecification](API_TagSpecification.md) objects
Required: No

## Response Elements
<a name="API_CreateSecondaryNetworkAcl_ResponseElements"></a>

The following elements are returned by the service.

 **clientToken**
Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.
Type: String

 **requestId**
The ID of the request.
Type: String

 **secondaryNetworkAcl**
Information about the secondary network ACL.
Type: [SecondaryNetworkAcl](API_SecondaryNetworkAcl.md) object

## Errors
<a name="API_CreateSecondaryNetworkAcl_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateSecondaryNetworkAcl_Examples"></a>

### Example – Create an IPv4 secondary network ACL in a secondary network
<a name="API_CreateSecondaryNetworkAcl_Example_1"></a>

This example creates an IPv4 secondary network ACL in a secondary network.

#### Sample Request
<a name="API_CreateSecondaryNetworkAcl_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=CreateSecondaryNetworkAcl
   &SecondaryNetworkId=sn-1234567890abcdef0
   &AddressType=ipv4
   &ClientToken=550e8400-e29b-41d4-a716-446655440000
   &TagSpecification.1.ResourceType=secondary-network-acl
   &TagSpecification.1.Tag.1.Key=Name
   &TagSpecification.1.Tag.1.Value=Prod%20Network%20ACL
   &TagSpecification.1.Tag.2.Key=Environment
   &TagSpecification.1.Tag.2.Value=Production
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateSecondaryNetworkAcl_Example_1_Response"></a>

```xml
<CreateSecondaryNetworkAclResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <secondaryNetworkAcl>
      <secondaryNetworkAclId>snacl-1234567890abcdef0</secondaryNetworkAclId>
      <secondaryNetworkAclArn>arn:aws:ec2:us-east-1:111122223333:secondary-network-acl/snacl-1234567890abcdef0</secondaryNetworkAclArn>
      <secondaryNetworkId>sn-1234567890abcdef0</secondaryNetworkId>
      <ownerId>111122223333</ownerId>
      <availabilityZoneId>use1-az1</availabilityZoneId>
      <availabilityZone>us-east-1a</availabilityZone>
      <addressType>ipv4</addressType>
      <state>create-in-progress</state>
      <tagSet>
         <item>
            <key>Name</key>
            <value>Prod Network ACL</value>
         </item>
         <item>
            <key>Environment</key>
            <value>Production</value>
         </item>
      </tagSet>
   </secondaryNetworkAcl>
   <clientToken>550e8400-e29b-41d4-a716-446655440000</clientToken>
</CreateSecondaryNetworkAclResponse>
```

## See Also
<a name="API_CreateSecondaryNetworkAcl_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateSecondaryNetworkAcl)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateSecondaryNetworkAcl)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateSecondaryNetworkAcl)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateSecondaryNetworkAcl)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateSecondaryNetworkAcl)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateSecondaryNetworkAcl)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateSecondaryNetworkAcl)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateSecondaryNetworkAcl)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateSecondaryNetworkAcl)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateSecondaryNetworkAcl)
