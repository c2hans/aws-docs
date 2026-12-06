---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-experiment-experimenttarget.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Experiment ExperimentTarget

The target that an experiment tests. Each run specifies the version of the target it tests.

## Syntax
<a name="aws-properties-cloudwatch-experiment-experimenttarget-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-experiment-experimenttarget-syntax.json"></a>

```json
{
  "[Definition](#cfn-cloudwatch-experiment-experimenttarget-definition)" : {{TargetDefinition}},
  "[Environment](#cfn-cloudwatch-experiment-experimenttarget-environment)" : {{String}},
  "[Name](#cfn-cloudwatch-experiment-experimenttarget-name)" : {{String}},
  "[ServiceName](#cfn-cloudwatch-experiment-experimenttarget-servicename)" : {{String}}
}
```

### YAML
<a name="aws-properties-cloudwatch-experiment-experimenttarget-syntax.yaml"></a>

```yaml
  [Definition](#cfn-cloudwatch-experiment-experimenttarget-definition): {{
    TargetDefinition}}
  [Environment](#cfn-cloudwatch-experiment-experimenttarget-environment): {{String}}
  [Name](#cfn-cloudwatch-experiment-experimenttarget-name): {{String}}
  [ServiceName](#cfn-cloudwatch-experiment-experimenttarget-servicename): {{String}}
```

## Properties
<a name="aws-properties-cloudwatch-experiment-experimenttarget-properties"></a>

`Definition`  <a name="cfn-cloudwatch-experiment-experimenttarget-definition"></a>
The kind of target and its identity. Cannot be changed after the experiment is created.
*Required*: Yes
*Type*: [TargetDefinition](aws-properties-cloudwatch-experiment-targetdefinition.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Environment`  <a name="cfn-cloudwatch-experiment-experimenttarget-environment"></a>
The environment the target runs in, for example beta or prod. Copied, with ServiceName, into every case and run record.
*Required*: Yes
*Type*: String
*Pattern*: `^[^\p{C}'\\]+$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Name`  <a name="cfn-cloudwatch-experiment-experimenttarget-name"></a>
A display name for the target.
*Required*: No
*Type*: String
*Pattern*: `^[^\p{C}]+$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`ServiceName`  <a name="cfn-cloudwatch-experiment-experimenttarget-servicename"></a>
The service.name of the target's spans. Copied, with Environment, into every case and run record. Control characters, apostrophes and backslashes are not allowed.
*Required*: Yes
*Type*: String
*Pattern*: `^[^\p{C}'\\]+$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
