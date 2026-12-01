---
source_url: https://docs.aws.amazon.com/redshift/latest/APIReference/API_CreateQev2IdcApplication.html
---

# CreateQev2IdcApplication

Creates an Amazon Redshift Query Editor (QEV2) IAM Identity Center application.

## Request Parameters
<a name="API_CreateQev2IdcApplication_RequestParameters"></a>

 For information about the parameters that are common to all actions, see [Common Parameters](CommonParameters.md).

 ** IdcDisplayName **
The display name for the Amazon Redshift Query Editor (QEV2) IAM Identity Center application. It appears in the console.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 127.
Pattern: `[\w+=,.@-]+`
Required: Yes

 ** IdcInstanceArn **
The Amazon Resource Name (ARN) of the IAM Identity Center instance used to create the Amazon Redshift Query Editor (QEV2) managed application.
Type: String
Length Constraints: Maximum length of 2147483647.
Required: Yes

 ** Qev2IdcApplicationName **
The name of the Amazon Redshift Query Editor (QEV2) application in IAM Identity Center.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-z][a-z0-9]*(-[a-z0-9]+)*`
Required: Yes

 **Tags.Tag.N**
A list of tags to associate with the application. Tags are key-value pairs that you can use to organize and identify your resources.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## Response Elements
<a name="API_CreateQev2IdcApplication_ResponseElements"></a>

The following element is returned by the service.

 ** Qev2IdcApplication **
Contains configuration and status information for an Amazon Redshift Query Editor (QEV2) application that is registered with IAM Identity Center.
Type: [Qev2IdcApplication](API_Qev2IdcApplication.md) object

## Errors
<a name="API_CreateQev2IdcApplication_Errors"></a>

For information about the errors that are common to all actions, see [Common Error Types](CommonErrors.md).

 ** DependentServiceAccessDenied **
A dependent service denied access for the integration.
HTTP Status Code: 403

 ** DependentServiceUnavailableFault **
Your request cannot be completed because a dependent internal service is temporarily unavailable. Wait 30 to 60 seconds and try again.
HTTP Status Code: 400

 ** Qev2IdcApplicationAlreadyExists **
The Amazon Redshift Query Editor (QEV2) IAM Identity Center application already exists. Use a different application name or describe existing applications to find the ARN.
HTTP Status Code: 400

 ** UnsupportedOperation **
The requested operation isn't supported.
HTTP Status Code: 400

## See Also
<a name="API_CreateQev2IdcApplication_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS Command Line Interface V2](https://docs.aws.amazon.com/goto/cli2/redshift-2012-12-01/CreateQev2IdcApplication)
+  [AWS SDK for .NET V4](https://docs.aws.amazon.com/goto/DotNetSDKV4/redshift-2012-12-01/CreateQev2IdcApplication)
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-2012-12-01/CreateQev2IdcApplication)
+  [AWS SDK for Go v2](https://docs.aws.amazon.com/goto/SdkForGoV2/redshift-2012-12-01/CreateQev2IdcApplication)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-2012-12-01/CreateQev2IdcApplication)
+  [AWS SDK for JavaScript V3](https://docs.aws.amazon.com/goto/SdkForJavaScriptV3/redshift-2012-12-01/CreateQev2IdcApplication)
+  [AWS SDK for Kotlin](https://docs.aws.amazon.com/goto/SdkForKotlin/redshift-2012-12-01/CreateQev2IdcApplication)
+  [AWS SDK for PHP V3](https://docs.aws.amazon.com/goto/SdkForPHPV3/redshift-2012-12-01/CreateQev2IdcApplication)
+  [AWS SDK for Python (Boto3)](https://docs.aws.amazon.com/goto/boto3/redshift-2012-12-01/CreateQev2IdcApplication)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-2012-12-01/CreateQev2IdcApplication)
