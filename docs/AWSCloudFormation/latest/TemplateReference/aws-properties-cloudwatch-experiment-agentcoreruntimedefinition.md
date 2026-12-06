---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-experiment-agentcoreruntimedefinition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Experiment AgentCoreRuntimeDefinition

An AgentCore Runtime target. Each run specifies one of its endpoints.

## Syntax
<a name="aws-properties-cloudwatch-experiment-agentcoreruntimedefinition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-experiment-agentcoreruntimedefinition-syntax.json"></a>

```json
{
  "[RuntimeArn](#cfn-cloudwatch-experiment-agentcoreruntimedefinition-runtimearn)" : {{String}}
}
```

### YAML
<a name="aws-properties-cloudwatch-experiment-agentcoreruntimedefinition-syntax.yaml"></a>

```yaml
  [RuntimeArn](#cfn-cloudwatch-experiment-agentcoreruntimedefinition-runtimearn): {{String}}
```

## Properties
<a name="aws-properties-cloudwatch-experiment-agentcoreruntimedefinition-properties"></a>

`RuntimeArn`  <a name="cfn-cloudwatch-experiment-agentcoreruntimedefinition-runtimearn"></a>
The ARN of the AgentCore Runtime.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
