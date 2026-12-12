---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_GetAwsOrganizationsFeatureState.html
---

# GetAwsOrganizationsFeatureState

Gets the state of the specified feature of the Amazon EC2 integration with AWS Organizations for your organization in the specified AWS Region. Call this operation from the management account or the delegated administrator for Amazon EC2.

For more information, see [Manage image organization path stamping](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-organizations-enable.html#ec2-organizations-manage-features) in the *Amazon EC2 User Guide*.

## Request Parameters
<a name="API_GetAwsOrganizationsFeatureState_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Feature**
The feature to check, for example `image-organization-path-stamping`.
Type: String
Valid Values: `image-organization-path-stamping`
Required: Yes

## Response Elements
<a name="API_GetAwsOrganizationsFeatureState_ResponseElements"></a>

The following elements are returned by the service.

 **feature**
The feature whose state is returned.
Type: String
Valid Values: `image-organization-path-stamping`

 **requestId**
The ID of the request.
Type: String

 **state**
The state of the feature in the specified AWS Region.
Type: String
Valid Values: `enabled | disabled`

## Errors
<a name="API_GetAwsOrganizationsFeatureState_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## See Also
<a name="API_GetAwsOrganizationsFeatureState_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/GetAwsOrganizationsFeatureState)
