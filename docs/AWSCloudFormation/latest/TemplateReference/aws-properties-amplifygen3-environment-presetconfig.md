---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-presetconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment PresetConfig

A predefined gradual rollout schedule.

## Syntax
<a name="aws-properties-amplifygen3-environment-presetconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-presetconfig-syntax.json"></a>

```json
{
  "[Preset](#cfn-amplifygen3-environment-presetconfig-preset)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-presetconfig-syntax.yaml"></a>

```yaml
  [Preset](#cfn-amplifygen3-environment-presetconfig-preset): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-presetconfig-properties"></a>

`Preset`  <a name="cfn-amplifygen3-environment-presetconfig-preset"></a>
The predefined gradual rollout schedule to use.
*Required*: Yes
*Type*: String
*Allowed values*: `ALL_AT_ONCE | CANARY_10_PERCENT_5_MINUTES | CANARY_10_PERCENT_15_MINUTES | CANARY_10_PERCENT_30_MINUTES | LINEAR_10_PERCENT_EVERY_1_MINUTE | LINEAR_10_PERCENT_EVERY_3_MINUTES | LINEAR_10_PERCENT_EVERY_10_MINUTES`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
