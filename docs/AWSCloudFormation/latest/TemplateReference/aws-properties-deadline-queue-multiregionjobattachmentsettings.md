---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-deadline-queue-multiregionjobattachmentsettings.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Deadline::Queue MultiRegionJobAttachmentSettings

<a name="aws-properties-deadline-queue-multiregionjobattachmentsettings-description"></a>The `MultiRegionJobAttachmentSettings` property type specifies Property description not available. for an [AWS::Deadline::Queue](aws-resource-deadline-queue.md).

## Syntax
<a name="aws-properties-deadline-queue-multiregionjobattachmentsettings-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-deadline-queue-multiregionjobattachmentsettings-syntax.json"></a>

```json
{
  "[Regions](#cfn-deadline-queue-multiregionjobattachmentsettings-regions)" : {{[ RegionalJobAttachmentSetting, ... ]}}
}
```

### YAML
<a name="aws-properties-deadline-queue-multiregionjobattachmentsettings-syntax.yaml"></a>

```yaml
  [Regions](#cfn-deadline-queue-multiregionjobattachmentsettings-regions): {{
    - RegionalJobAttachmentSetting}}
```

## Properties
<a name="aws-properties-deadline-queue-multiregionjobattachmentsettings-properties"></a>

`Regions`  <a name="cfn-deadline-queue-multiregionjobattachmentsettings-regions"></a>
Property description not available.
*Required*: Yes
*Type*: Array of [RegionalJobAttachmentSetting](aws-properties-deadline-queue-regionaljobattachmentsetting.md)
*Minimum*: `1`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
