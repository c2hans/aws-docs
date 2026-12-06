---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateSecondaryNetworkAclAssociation.html
---

# CreateSecondaryNetworkAclAssociation

Associates a secondary network ACL with a secondary subnet. The secondary network ACL and the secondary subnet must belong to the same secondary network. The address family of the secondary network ACL must match the address family of the secondary subnet's CIDR block. This operation is supported only for secondary subnets in `virtual-edge` secondary networks.

## Request Parameters
<a name="API_CreateSecondaryNetworkAclAssociation_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **ClientToken**
Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see [Ensure Idempotency](https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html).
Type: String
Required: No

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **SecondaryNetworkAclId**
The ID of the secondary network ACL.
Type: String
Required: Yes

 **SecondarySubnetId**
The ID of the secondary subnet.
Type: String
Required: Yes

 **TagSpecification.N**
The tags to assign to the secondary network ACL association.
Type: Array of [TagSpecification](API_TagSpecification.md) objects
Required: No

## Response Elements
<a name="API_CreateSecondaryNetworkAclAssociation_ResponseElements"></a>

The following elements are returned by the service.

 **clientToken**
Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.
Type: String

 **requestId**
The ID of the request.
Type: String

 **secondaryNetworkAclAssociation**
Information about the secondary network ACL association.
Type: [SecondaryNetworkAclAssociation](API_SecondaryNetworkAclAssociation.md) object

## Errors
<a name="API_CreateSecondaryNetworkAclAssociation_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## Examples
<a name="API_CreateSecondaryNetworkAclAssociation_Examples"></a>

### Example – Associate a secondary network ACL with a secondary subnet
<a name="API_CreateSecondaryNetworkAclAssociation_Example_1"></a>

This example associates a secondary network ACL with a secondary subnet.

#### Sample Request
<a name="API_CreateSecondaryNetworkAclAssociation_Example_1_Request"></a>

```
https://ec2.us-east-1.amazonaws.com/?Action=CreateSecondaryNetworkAclAssociation
   &SecondaryNetworkAclId=snacl-1234567890abcdef0
   &SecondarySubnetId=ss-1234567890abcdef0
   &ClientToken=550e8400-e29b-41d4-a716-446655440000
   &TagSpecification.1.ResourceType=secondary-network-acl-association
   &TagSpecification.1.Tag.1.Key=Name
   &TagSpecification.1.Tag.1.Value=Prod%20Network%20ACL%20Association
   &TagSpecification.1.Tag.2.Key=Environment
   &TagSpecification.1.Tag.2.Value=Production
   &AUTHPARAMS
```

#### Sample Response
<a name="API_CreateSecondaryNetworkAclAssociation_Example_1_Response"></a>

```xml
<CreateSecondaryNetworkAclAssociationResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
   <requestId>59dbff89-35bd-4eac-99ed-be587EXAMPLE</requestId>
   <secondaryNetworkAclAssociation>
      <secondaryNetworkAclAssociationId>snacl-assoc-1234567890abcdef0</secondaryNetworkAclAssociationId>
      <secondaryNetworkAclAssociationArn>arn:aws:ec2:us-east-1:111122223333:secondary-network-acl-association/snacl-assoc-1234567890abcdef0</secondaryNetworkAclAssociationArn>
      <secondaryNetworkAclId>snacl-1234567890abcdef0</secondaryNetworkAclId>
      <secondarySubnetId>ss-1234567890abcdef0</secondarySubnetId>
      <ownerId>111122223333</ownerId>
      <availabilityZoneId>use1-az1</availabilityZoneId>
      <availabilityZone>us-east-1a</availabilityZone>
      <state>create-in-progress</state>
      <tagSet>
         <item>
            <key>Name</key>
            <value>Prod Network ACL Association</value>
         </item>
         <item>
            <key>Environment</key>
            <value>Production</value>
         </item>
      </tagSet>
   </secondaryNetworkAclAssociation>
   <clientToken>550e8400-e29b-41d4-a716-446655440000</clientToken>
</CreateSecondaryNetworkAclAssociationResponse>
```

## See Also
<a name="API_CreateSecondaryNetworkAclAssociation_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/CreateSecondaryNetworkAclAssociation)
