---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ResetSecurityGroupAttribute.html
---

# ResetSecurityGroupAttribute

Resets an attribute of the specified security group to its default value. To reset `MaxRules` and use your account-level quota for inbound or outbound rules per security group, specify `maxRules` for `Attribute`.

The reset is asynchronous. To check the result, use [DescribeSecurityGroups](API_DescribeSecurityGroups.md). The reset fails if the security group has more rules than that quota, or if a network interface that uses the security group would exceed one of its security group quotas. If another update is in progress, the request fails with an `IncorrectState` error.

For more information about `MaxRules` and security group quotas, see [Amazon VPC quotas](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html#vpc-limits-security-groups) in the *Amazon VPC User Guide*.

## Request Parameters
<a name="API_ResetSecurityGroupAttribute_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **Attribute**
The name of the attribute to reset. Specify `maxRules`.
Type: String
Valid Values: `maxRules`
Required: Yes

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **GroupId**
The ID of the security group.
Type: String
Required: Yes

## Response Elements
<a name="API_ResetSecurityGroupAttribute_ResponseElements"></a>

The following elements are returned by the service.

 **groupId**
The ID of the security group.
Type: String

 **maxRulesUpdate**
The status of the update.
Type: [MaxRulesUpdate](API_MaxRulesUpdate.md) object

 **requestId**
The ID of the request.
Type: String

## Errors
<a name="API_ResetSecurityGroupAttribute_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## See Also
<a name="API_ResetSecurityGroupAttribute_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/ResetSecurityGroupAttribute)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/ResetSecurityGroupAttribute)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/ResetSecurityGroupAttribute)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/ResetSecurityGroupAttribute)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/ResetSecurityGroupAttribute)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/ResetSecurityGroupAttribute)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/ResetSecurityGroupAttribute)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/ResetSecurityGroupAttribute)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/ResetSecurityGroupAttribute)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/ResetSecurityGroupAttribute)
