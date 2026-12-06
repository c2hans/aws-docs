---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudwatch-experiment.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Experiment

Resource Type definition for `AWS::CloudWatch::Experiment`. An experiment evaluates a fixed target, such as an AI agent, over a series of runs. Each run tests a version of the target against a dataset's cases and is scored by evaluators. The experiment fixes the target and the type; its name, description and configuration can be updated.

## Syntax
<a name="aws-resource-cloudwatch-experiment-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-cloudwatch-experiment-syntax.json"></a>

```json
{
  "Type" : "AWS::CloudWatch::Experiment",
  "Properties" : {
      "[Description](#cfn-cloudwatch-experiment-description)" : {{String}},
      "[ExperimentConfig](#cfn-cloudwatch-experiment-experimentconfig)" : {{ExperimentConfig}},
      "[ExperimentType](#cfn-cloudwatch-experiment-experimenttype)" : {{String}},
      "[Name](#cfn-cloudwatch-experiment-name)" : {{String}},
      "[Tags](#cfn-cloudwatch-experiment-tags)" : {{[ Tag, ... ]}},
      "[Target](#cfn-cloudwatch-experiment-target)" : {{ExperimentTarget}}
    }
}
```

### YAML
<a name="aws-resource-cloudwatch-experiment-syntax.yaml"></a>

```yaml
Type: AWS::CloudWatch::Experiment
Properties:
  [Description](#cfn-cloudwatch-experiment-description): {{String}}
  [ExperimentConfig](#cfn-cloudwatch-experiment-experimentconfig): {{
    ExperimentConfig}}
  [ExperimentType](#cfn-cloudwatch-experiment-experimenttype): {{String}}
  [Name](#cfn-cloudwatch-experiment-name): {{String}}
  [Tags](#cfn-cloudwatch-experiment-tags): {{
    - Tag}}
  [Target](#cfn-cloudwatch-experiment-target): {{
    ExperimentTarget}}
```

## Properties
<a name="aws-resource-cloudwatch-experiment-properties"></a>

`Description`  <a name="cfn-cloudwatch-experiment-description"></a>
A description of the experiment. Up to 1,024 characters, with no control characters.
*Required*: No
*Type*: String
*Pattern*: `^[^\p{C}]*$`
*Maximum*: `1024`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ExperimentConfig`  <a name="cfn-cloudwatch-experiment-experimentconfig"></a>
The configuration for the experiment's type. Its member must match ExperimentType: a DATASET experiment takes ExperimentConfig.Dataset.
*Required*: Yes
*Type*: [ExperimentConfig](aws-properties-cloudwatch-experiment-experimentconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ExperimentType`  <a name="cfn-cloudwatch-experiment-experimenttype"></a>
The type of the experiment, which determines what its runs test the target against. Cannot be changed after the experiment is created.
*Required*: Yes
*Type*: String
*Allowed values*: `DATASET`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Name`  <a name="cfn-cloudwatch-experiment-name"></a>
The name of the experiment, 1 to 256 characters with no control characters.
*Required*: No
*Type*: String
*Pattern*: `^[^\p{C}]*$`
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tags`  <a name="cfn-cloudwatch-experiment-tags"></a>
An array of key-value pairs to apply to this resource.
*Required*: No
*Type*: Array of [Tag](aws-properties-cloudwatch-experiment-tag.md)
*Maximum*: `50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Target`  <a name="cfn-cloudwatch-experiment-target"></a>
The target that the experiment tests, including its service name, environment, and definition. Cannot be changed after the experiment is created.
*Required*: Yes
*Type*: [ExperimentTarget](aws-properties-cloudwatch-experiment-experimenttarget.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-cloudwatch-experiment-return-values"></a>

### Ref
<a name="aws-resource-cloudwatch-experiment-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the value of the `Arn` property.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

### Fn::GetAtt
<a name="aws-resource-cloudwatch-experiment-return-values-fn--getatt"></a>

The `Fn::GetAtt` intrinsic function returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using the `Fn::GetAtt` intrinsic function, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html).

####
<a name="aws-resource-cloudwatch-experiment-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the experiment.

`CreatedAt`  <a name="CreatedAt-fn::getatt"></a>
The time the experiment was created, in ISO 8601 format (UTC).

`ExperimentId`  <a name="ExperimentId-fn::getatt"></a>
The ID of the experiment, generated by the service when the experiment is created: "exp-" followed by 26 characters.

`UpdatedAt`  <a name="UpdatedAt-fn::getatt"></a>
The time the experiment was last updated, in ISO 8601 format (UTC).
