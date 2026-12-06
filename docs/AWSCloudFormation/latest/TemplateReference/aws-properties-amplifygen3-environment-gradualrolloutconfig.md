---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-gradualrolloutconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment GradualRolloutConfig

The schedule that Amplify Gen 3 uses to shift traffic to a new deployment gradually.

## Syntax
<a name="aws-properties-amplifygen3-environment-gradualrolloutconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-gradualrolloutconfig-syntax.json"></a>

```json
{
  "[PresetConfig](#cfn-amplifygen3-environment-gradualrolloutconfig-presetconfig)" : {{PresetConfig}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-gradualrolloutconfig-syntax.yaml"></a>

```yaml
  [PresetConfig](#cfn-amplifygen3-environment-gradualrolloutconfig-presetconfig): {{
    PresetConfig}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-gradualrolloutconfig-properties"></a>

`PresetConfig`  <a name="cfn-amplifygen3-environment-gradualrolloutconfig-presetconfig"></a>
The predefined gradual rollout schedule.
*Required*: Yes
*Type*: [PresetConfig](aws-properties-amplifygen3-environment-presetconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
