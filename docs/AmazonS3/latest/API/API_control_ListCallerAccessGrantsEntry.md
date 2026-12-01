---
source_url: https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListCallerAccessGrantsEntry.html
---

# ListCallerAccessGrantsEntry

Part of `ListCallerAccessGrantsResult`. Each entry includes the permission level (READ, WRITE, or READWRITE) and the grant scope of the access grant. Each entry also includes the ARN of the S3 Access Grants instance in which the grant was created. If the grant also includes an application ARN, the grantee can only access the S3 data through this application.

## Contents
<a name="API_control_ListCallerAccessGrantsEntry_Contents"></a>

 ** AccessGrantsInstanceArn **   <a name="AmazonS3-Type-control_ListCallerAccessGrantsEntry-AccessGrantsInstanceArn"></a>
The Amazon Resource Name (ARN) of the S3 Access Grants instance in which the grant was created.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2048.
Pattern: `arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/[a-zA-Z0-9\-]+`
Required: No

 ** ApplicationArn **   <a name="AmazonS3-Type-control_ListCallerAccessGrantsEntry-ApplicationArn"></a>
The Amazon Resource Name (ARN) of an AWS IAM Identity Center application associated with your Identity Center instance. If the grant includes an application ARN, the grantee can only access the S3 data through this application.
Grants with an application ARN match only users who sign in through an IAM Identity Center instance that uses the legacy experience, not the simplified experience for trusted identity propagation.
Type: String
Length Constraints: Minimum length of 10. Maximum length of 1224.
Pattern: `arn:[^:]+:sso::\d{12}:application/.*$`
Required: No

 ** GrantScope **   <a name="AmazonS3-Type-control_ListCallerAccessGrantsEntry-GrantScope"></a>
The S3 path of the data to which you have been granted access.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 2000.
Pattern: `^.+$`
Required: No

 ** Permission **   <a name="AmazonS3-Type-control_ListCallerAccessGrantsEntry-Permission"></a>
The type of permission granted, which can be one of the following values:
+  `READ` - Grants read-only access to the S3 data.
+  `WRITE` - Grants write-only access to the S3 data.
+  `READWRITE` - Grants both read and write access to the S3 data.
Type: String
Valid Values: `READ | WRITE | READWRITE`
Required: No

## See Also
<a name="API_control_ListCallerAccessGrantsEntry_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/s3control-2018-08-20/ListCallerAccessGrantsEntry)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/s3control-2018-08-20/ListCallerAccessGrantsEntry)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/s3control-2018-08-20/ListCallerAccessGrantsEntry)
