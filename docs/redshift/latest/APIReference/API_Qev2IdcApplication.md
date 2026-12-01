---
source_url: https://docs.aws.amazon.com/redshift/latest/APIReference/API_Qev2IdcApplication.html
---

# Qev2IdcApplication

Contains configuration and status information for an Amazon Redshift Query Editor (QEV2) application that is registered with IAM Identity Center.

## Contents
<a name="API_Qev2IdcApplication_Contents"></a>

**Note**
In the following list, the required parameters are described first.

 ** IdcDisplayName **
The display name for the Amazon Redshift Query Editor (QEV2) IAM Identity Center application. It appears in the console.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 127.
Pattern: `[\w+=,.@-]+`
Required: No

 ** IdcInstanceArn **
The Amazon Resource Name (ARN) for the IAM Identity Center instance that the Amazon Redshift Query Editor (QEV2) application integrates with.
Type: String
Length Constraints: Maximum length of 2147483647.
Required: No

 ** IdcManagedApplicationArn **
The Amazon Resource Name (ARN) for the Amazon Redshift Query Editor (QEV2) IAM Identity Center managed application.
Type: String
Length Constraints: Maximum length of 2147483647.
Required: No

 ** IdcOnboardStatus **
The onboarding status for the Amazon Redshift Query Editor (QEV2) IAM Identity Center application.
Type: String
Length Constraints: Maximum length of 2147483647.
Required: No

 ** Qev2IdcApplicationArn **
The Amazon Resource Name (ARN) for the Amazon Redshift Query Editor (QEV2) application that integrates with IAM Identity Center.
Type: String
Length Constraints: Maximum length of 2147483647.
Required: No

 ** Qev2IdcApplicationName **
The name of the Amazon Redshift Query Editor (QEV2) application in IAM Identity Center.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-z][a-z0-9]*(-[a-z0-9]+)*`
Required: No

 ** Tags.Tag.N **
A list of tags associated with the application. Tags are key-value pairs that you can use to organize and identify your resources.
Type: Array of [Tag](API_Tag.md) objects
Required: No

## See Also
<a name="API_Qev2IdcApplication_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/redshift-2012-12-01/Qev2IdcApplication)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/redshift-2012-12-01/Qev2IdcApplication)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/redshift-2012-12-01/Qev2IdcApplication)
