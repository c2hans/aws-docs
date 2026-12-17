---
source_url: https://docs.aws.amazon.com/deadline-cloud/latest/APIReference/API_JobAttachmentSettings.html
---

# JobAttachmentSettings

The job attachment settings. These are the Amazon S3 bucket name and the Amazon S3 prefix.

## Contents
<a name="API_JobAttachmentSettings_Contents"></a>

 ** rootPrefix **   <a name="deadlinecloud-Type-JobAttachmentSettings-rootPrefix"></a>
The root prefix.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z0-9-_/]+`
Required: Yes

 ** s3BucketName **   <a name="deadlinecloud-Type-JobAttachmentSettings-s3BucketName"></a>
The Amazon S3 bucket name.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

 ** multiRegionSettings **   <a name="deadlinecloud-Type-JobAttachmentSettings-multiRegionSettings"></a>
The job attachment storage for additional AWS Regions when the queue is associated with a multi-Region fleet. Workers in each additional Region read job attachments data from the bucket configured for that Region instead of accessing the home Region's bucket. If not provided, the queue has no additional-Region job attachment storage and can't be associated with a multi-Region fleet.
Type: [MultiRegionJobAttachmentSettings](API_MultiRegionJobAttachmentSettings.md) object
Required: No

## See Also
<a name="API_JobAttachmentSettings_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/deadline-2023-10-12/JobAttachmentSettings)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/deadline-2023-10-12/JobAttachmentSettings)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/deadline-2023-10-12/JobAttachmentSettings)
