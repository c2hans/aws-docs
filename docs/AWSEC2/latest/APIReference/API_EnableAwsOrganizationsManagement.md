---
source_url: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_EnableAwsOrganizationsManagement.html
---

# EnableAwsOrganizationsManagement

Enables the Amazon EC2 integration with AWS Organizations for your organization in the specified AWS Region. Call this operation from the management account, after you enable trusted access for the service principal `organizations.ec2.amazonaws.com` in AWS Organizations.

This operation creates the service-linked role `AWSServiceRoleForEC2Organizations` in the management account if it doesn't exist yet. No feature is enabled by default. To enable image organization path stamping in the same call, pass `image-organization-path-stamping` in the `Features` parameter.

For more information, see [Set up the Amazon EC2 integration with AWS Organizations](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-organizations-enable.html) in the *Amazon EC2 User Guide*.

## Request Parameters
<a name="API_EnableAwsOrganizationsManagement_RequestParameters"></a>

The following parameters are for this specific action. For more information about required and optional parameters that are common to all actions, see [Common Query Parameters](CommonParameters.md).

 **DryRun**
Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is `DryRunOperation`. Otherwise, it is `UnauthorizedOperation`.
Type: Boolean
Required: No

 **Feature.N**
The features to enable in the specified AWS Region when you turn on the integration. Features that you pass here need no further enablement in that Region. To enable a feature later in the same Region, use [EnableAwsOrganizationsFeature](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_EnableAwsOrganizationsFeature.html).
Type: Array of strings
Valid Values: `image-organization-path-stamping`
Required: No

## Response Elements
<a name="API_EnableAwsOrganizationsManagement_ResponseElements"></a>

The following elements are returned by the service.

 **requestId**
The ID of the request.
Type: String

 **return**
Returns `true` if the request succeeds; otherwise, it returns an error.
Type: Boolean

## Errors
<a name="API_EnableAwsOrganizationsManagement_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

## See Also
<a name="API_EnableAwsOrganizationsManagement_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/ec2-2016-11-15/EnableAwsOrganizationsManagement)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/ec2-2016-11-15/EnableAwsOrganizationsManagement)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/ec2-2016-11-15/EnableAwsOrganizationsManagement)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/ec2-2016-11-15/EnableAwsOrganizationsManagement)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/ec2-2016-11-15/EnableAwsOrganizationsManagement)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/ec2-2016-11-15/EnableAwsOrganizationsManagement)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/ec2-2016-11-15/EnableAwsOrganizationsManagement)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/ec2-2016-11-15/EnableAwsOrganizationsManagement)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/ec2-2016-11-15/EnableAwsOrganizationsManagement)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/ec2-2016-11-15/EnableAwsOrganizationsManagement)
