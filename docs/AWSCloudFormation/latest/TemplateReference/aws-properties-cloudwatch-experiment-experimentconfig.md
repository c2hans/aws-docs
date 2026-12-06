---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-experiment-experimentconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Experiment ExperimentConfig

The configuration for an experiment's type. Set exactly one member, matching ExperimentType.

## Syntax
<a name="aws-properties-cloudwatch-experiment-experimentconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-experiment-experimentconfig-syntax.json"></a>

```json
{
  "[Dataset](#cfn-cloudwatch-experiment-experimentconfig-dataset)" : {{DatasetExperimentConfig}}
}
```

### YAML
<a name="aws-properties-cloudwatch-experiment-experimentconfig-syntax.yaml"></a>

```yaml
  [Dataset](#cfn-cloudwatch-experiment-experimentconfig-dataset): {{
    DatasetExperimentConfig}}
```

## Properties
<a name="aws-properties-cloudwatch-experiment-experimentconfig-properties"></a>

`Dataset`  <a name="cfn-cloudwatch-experiment-experimentconfig-dataset"></a>
Property description not available.
*Required*: Yes
*Type*: [DatasetExperimentConfig](aws-properties-cloudwatch-experiment-datasetexperimentconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
