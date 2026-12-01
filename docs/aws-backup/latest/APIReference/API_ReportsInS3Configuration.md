---
source_url: https://docs.aws.amazon.com/aws-backup/latest/APIReference/API_ReportsInS3Configuration.html
---

# ReportsInS3Configuration

Contains information about where AWS Backup delivers file-level error reports for jobs in a local backup vault, and which resource types the reports cover.

## Contents
<a name="API_ReportsInS3Configuration_Contents"></a>

 ** BucketName **   <a name="Backup-Type-ReportsInS3Configuration-BucketName"></a>
The name of the Amazon S3 bucket that receives the reports.
The name must be between 3 and 63 characters and can contain only lowercase letters, numbers, periods (.), and hyphens (-).
Type: String
Length Constraints: Minimum length of 3. Maximum length of 63.
Pattern: `^[a-z0-9]+([.\-][a-z0-9]+)*$`
Required: Yes

 ** ExpectedBucketOwner **   <a name="Backup-Type-ReportsInS3Configuration-ExpectedBucketOwner"></a>
The 12-digit account ID of the owner of the Amazon S3 bucket. The account must be your own account or an account in the same organization in AWS Organizations. If the bucket is owned by a different account, AWS Backup doesn't deliver the report.
Type: String
Pattern: `^[0-9]{12}$`
Required: Yes

 ** ResourceTypes **   <a name="Backup-Type-ReportsInS3Configuration-ResourceTypes"></a>
The resource types to deliver file-level error reports for. Specify at least one resource type, and specify each resource type only once. Each resource type must support file-level error reports.
To get the resource types available in your account, use the `GetSupportedResourceTypes` API.
Type: Array of strings
Pattern: `^[a-zA-Z0-9\-\_\.]{1,50}$`
Required: Yes

 ** KeyPrefix **   <a name="Backup-Type-ReportsInS3Configuration-KeyPrefix"></a>
The prefix that AWS Backup adds to the object key of each report. If not specified, there is no prefix.
The prefix can be up to 200 characters and can contain letters, numbers, and the characters \! - \_ . \* ' ( ) /.
Type: String
Length Constraints: Minimum length of 0. Maximum length of 200.
Required: No

## See Also
<a name="API_ReportsInS3Configuration_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/backup-2018-11-15/ReportsInS3Configuration)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/backup-2018-11-15/ReportsInS3Configuration)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/backup-2018-11-15/ReportsInS3Configuration)
