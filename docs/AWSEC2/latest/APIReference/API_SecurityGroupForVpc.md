---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_SecurityGroupForVpc.html
---

# SecurityGroupForVpc

A security group that can be used by interfaces in the VPC.

## Contents
<a name="API_SecurityGroupForVpc_Contents"></a>

 ** description **
The security group's description.
Type: String
Required: No

 ** groupId **
The security group ID.
Type: String
Required: No

 ** groupName **
The security group name.
Type: String
Required: No

 ** maxRules **
The maximum number of inbound or outbound rules for the security group.
Type: Integer
Required: No

 ** ownerId **
The security group owner ID.
Type: String
Required: No

 ** primaryVpcId **
The VPC ID in which the security group was created.
Type: String
Required: No

 ** TagSet.N **
The security group tags.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## See Also
<a name="API_SecurityGroupForVpc_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/SecurityGroupForVpc)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/SecurityGroupForVpc)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/SecurityGroupForVpc)
