---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-deadline-queue-jobattachmentsettings.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Deadline::Queue JobAttachmentSettings

The job attachment settings. These are the Amazon S3 bucket name and the Amazon S3 prefix.

## Syntax
<a name="aws-properties-deadline-queue-jobattachmentsettings-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-deadline-queue-jobattachmentsettings-syntax.json"></a>

```json
{
  "[MultiRegionSettings](#cfn-deadline-queue-jobattachmentsettings-multiregionsettings)" : {{MultiRegionJobAttachmentSettings}},
  "[RootPrefix](#cfn-deadline-queue-jobattachmentsettings-rootprefix)" : {{String}},
  "[S3BucketName](#cfn-deadline-queue-jobattachmentsettings-s3bucketname)" : {{String}}
}
```

### YAML
<a name="aws-properties-deadline-queue-jobattachmentsettings-syntax.yaml"></a>

```yaml
  [MultiRegionSettings](#cfn-deadline-queue-jobattachmentsettings-multiregionsettings): {{
    MultiRegionJobAttachmentSettings}}
  [RootPrefix](#cfn-deadline-queue-jobattachmentsettings-rootprefix): {{String}}
  [S3BucketName](#cfn-deadline-queue-jobattachmentsettings-s3bucketname): {{String}}
```

## Properties
<a name="aws-properties-deadline-queue-jobattachmentsettings-properties"></a>

`MultiRegionSettings`  <a name="cfn-deadline-queue-jobattachmentsettings-multiregionsettings"></a>
Property description not available.
*Required*: No
*Type*: [MultiRegionJobAttachmentSettings](aws-properties-deadline-queue-multiregionjobattachmentsettings.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RootPrefix`  <a name="cfn-deadline-queue-jobattachmentsettings-rootprefix"></a>
The root prefix.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `63`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3BucketName`  <a name="cfn-deadline-queue-jobattachmentsettings-s3bucketname"></a>
The Amazon S3 bucket name.
*Required*: Yes
*Type*: String
*Pattern*: `(?!^(\d+\.)+\d+$)(^(([a-z0-9]|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]|[a-z0-9][a-z0-9\-]*[a-z0-9])$)`
*Minimum*: `3`
*Maximum*: `63`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
