---
source_url: https://docs.aws.amazon.com/deadline-cloud/latest/APIReference/API_MultiRegionJobAttachmentSettings.html
---

# MultiRegionJobAttachmentSettings

Describes where a queue's job attachments data is stored across additional AWS Regions for use with a multi-Region fleet.

## Contents
<a name="API_MultiRegionJobAttachmentSettings_Contents"></a>

 ** regions **   <a name="deadlinecloud-Type-MultiRegionJobAttachmentSettings-regions"></a>
The per-Region job attachment storage settings. When the queue is associated with a multi-Region fleet, every additional Region of the fleet must have an entry.
Type: Array of [RegionalJobAttachmentSetting](API_RegionalJobAttachmentSetting.md) objects
Array Members: Minimum number of 1 item. Maximum number of 100 items.
Required: Yes

## See Also
<a name="API_MultiRegionJobAttachmentSettings_SeeAlso"></a>

For more information about using this API in one of the language-specific AWS SDKs, see the following:
+  [AWS SDK for C\+\+](https://docs.aws.amazon.com/goto/SdkForCpp/deadline-2023-10-12/MultiRegionJobAttachmentSettings)
+  [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/deadline-2023-10-12/MultiRegionJobAttachmentSettings)
+  [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/deadline-2023-10-12/MultiRegionJobAttachmentSettings)
