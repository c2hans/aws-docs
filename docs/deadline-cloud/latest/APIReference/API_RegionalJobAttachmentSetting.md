---
source_url: https://docs.aws.amazon.com/deadline-cloud/latest/APIReference/API_RegionalJobAttachmentSetting.html
---

# RegionalJobAttachmentSetting

The job attachments storage settings for a single additional AWS Region, including the Amazon S3 bucket name and an optional Amazon S3 prefix.

## Contents
<a name="API_RegionalJobAttachmentSetting_Contents"></a>

 ** region **   <a name="deadlinecloud-Type-RegionalJobAttachmentSetting-region"></a>
The AWS Region (for example, `us-west-2`) that these job attachments storage settings apply to.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 64.
Required: Yes

 ** rootPrefix **   <a name="deadlinecloud-Type-RegionalJobAttachmentSetting-rootPrefix"></a>
The root prefix for job attachments storage in this Region.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 63.
Pattern: `[a-zA-Z0-9-_/]+`
Required: Yes

 ** s3BucketName **   <a name="deadlinecloud-Type-RegionalJobAttachmentSetting-s3BucketName"></a>
The Amazon S3 bucket name for job attachments storage in this Region.
Type: String
Length Constraints: Minimum length of 1. Maximum length of 255.
Required: Yes

## See Also
<a name="API_RegionalJobAttachmentSetting_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/deadline-2023-10-12/RegionalJobAttachmentSetting)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/deadline-2023-10-12/RegionalJobAttachmentSetting)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/deadline-2023-10-12/RegionalJobAttachmentSetting)
