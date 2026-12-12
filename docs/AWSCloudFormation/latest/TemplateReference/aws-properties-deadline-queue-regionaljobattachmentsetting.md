---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-deadline-queue-regionaljobattachmentsetting.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Deadline::Queue RegionalJobAttachmentSetting

<a name="aws-properties-deadline-queue-regionaljobattachmentsetting-description"></a>The `RegionalJobAttachmentSetting` property type specifies Property description not available. for an [AWS::Deadline::Queue](aws-resource-deadline-queue.md).

## Syntax
<a name="aws-properties-deadline-queue-regionaljobattachmentsetting-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-deadline-queue-regionaljobattachmentsetting-syntax.json"></a>

```json
{
  "[Region](#cfn-deadline-queue-regionaljobattachmentsetting-region)" : {{String}},
  "[RootPrefix](#cfn-deadline-queue-regionaljobattachmentsetting-rootprefix)" : {{String}},
  "[S3BucketName](#cfn-deadline-queue-regionaljobattachmentsetting-s3bucketname)" : {{String}}
}
```

### YAML
<a name="aws-properties-deadline-queue-regionaljobattachmentsetting-syntax.yaml"></a>

```yaml
  [Region](#cfn-deadline-queue-regionaljobattachmentsetting-region): {{String}}
  [RootPrefix](#cfn-deadline-queue-regionaljobattachmentsetting-rootprefix): {{String}}
  [S3BucketName](#cfn-deadline-queue-regionaljobattachmentsetting-s3bucketname): {{String}}
```

## Properties
<a name="aws-properties-deadline-queue-regionaljobattachmentsetting-properties"></a>

`Region`  <a name="cfn-deadline-queue-regionaljobattachmentsetting-region"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RootPrefix`  <a name="cfn-deadline-queue-regionaljobattachmentsetting-rootprefix"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `63`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`S3BucketName`  <a name="cfn-deadline-queue-regionaljobattachmentsetting-s3bucketname"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `(?!^(\d+\.)+\d+$)(^(([a-z0-9]|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]|[a-z0-9][a-z0-9\-]*[a-z0-9])$)`
*Minimum*: `3`
*Maximum*: `63`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
