---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ModifySecurityGroupAttribute.html
---

# ModifySecurityGroupAttribute

Modifies an attribute of the specified security group. To modify the maximum number of inbound or outbound rules, specify `MaxRules`. If you don't specify an attribute, the request fails. Use `MaxRules` to set a limit for one security group that differs from your quota for inbound or outbound rules per security group. The value applies separately to IPv4 inbound, IPv4 outbound, IPv6 inbound, and IPv6 outbound rules.

The update is asynchronous. The operation returns `maxRulesUpdate` with a status of `modify-in-progress`. To check the result, use [DescribeSecurityGroups](API_DescribeSecurityGroups.md). The update fails if the security group has more rules than the new value, or if a network interface that uses the security group would exceed its quota for security group rules per network interface. If another update is in progress, the request fails with an `IncorrectState` error. To remove `MaxRules`, use [ResetSecurityGroupAttribute](API_ResetSecurityGroupAttribute.md).

For more information about `MaxRules` and security group quotas, see [Amazon VPC quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-security-groups) in the *Amazon VPC User Guide*.

## Request Parameters
<a name="API_ModifySecurityGroupAttribute_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **GroupId**
The ID of the security group.
Type: String
Required: Yes

 **MaxRules**
The maximum number of inbound or outbound rules for the security group. The value must be at least 1 and can't exceed your quota for security group rules per network interface. If the security group has a `MaxRules` value, the new value must differ from it.
Type: Integer
Required: No

## Response Elements
<a name="API_ModifySecurityGroupAttribute_ResponseElements"></a>

The following elements are returned by the service.

 **groupId**
The ID of the security group.
Type: String

 **maxRulesUpdate**
The status and requested value of the update.
Type: [MaxRulesUpdate](API_MaxRulesUpdate.md) object

 **requestId**
The ID of the request.
Type: String

## Errors
<a name="API_ModifySecurityGroupAttribute_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## See Also
<a name="API_ModifySecurityGroupAttribute_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/ModifySecurityGroupAttribute)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/ModifySecurityGroupAttribute)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/ModifySecurityGroupAttribute)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/ModifySecurityGroupAttribute)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/ModifySecurityGroupAttribute)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/ModifySecurityGroupAttribute)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/ModifySecurityGroupAttribute)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/ModifySecurityGroupAttribute)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/ModifySecurityGroupAttribute)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/ModifySecurityGroupAttribute)
