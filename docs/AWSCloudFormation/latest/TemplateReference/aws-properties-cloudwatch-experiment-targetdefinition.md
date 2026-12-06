---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-experiment-targetdefinition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Experiment TargetDefinition

The kind of target, with its identity. Set exactly one member.

## Syntax
<a name="aws-properties-cloudwatch-experiment-targetdefinition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-experiment-targetdefinition-syntax.json"></a>

```json
{
  "[AgentCoreRuntime](#cfn-cloudwatch-experiment-targetdefinition-agentcoreruntime)" : {{AgentCoreRuntimeDefinition}},
  "[Custom](#cfn-cloudwatch-experiment-targetdefinition-custom)" : {{Json}},
  "[HttpsEndpoint](#cfn-cloudwatch-experiment-targetdefinition-httpsendpoint)" : {{HttpsEndpointDefinition}}
}
```

### YAML
<a name="aws-properties-cloudwatch-experiment-targetdefinition-syntax.yaml"></a>

```yaml
  [AgentCoreRuntime](#cfn-cloudwatch-experiment-targetdefinition-agentcoreruntime): {{
    AgentCoreRuntimeDefinition}}
  [Custom](#cfn-cloudwatch-experiment-targetdefinition-custom): {{Json}}
  [HttpsEndpoint](#cfn-cloudwatch-experiment-targetdefinition-httpsendpoint): {{
    HttpsEndpointDefinition}}
```

## Properties
<a name="aws-properties-cloudwatch-experiment-targetdefinition-properties"></a>

`AgentCoreRuntime`  <a name="cfn-cloudwatch-experiment-targetdefinition-agentcoreruntime"></a>
Property description not available.
*Required*: No
*Type*: [AgentCoreRuntimeDefinition](aws-properties-cloudwatch-experiment-agentcoreruntimedefinition.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Custom`  <a name="cfn-cloudwatch-experiment-targetdefinition-custom"></a>
Any other target, such as a prompt, a model, or a script. Used by runs reported from your own code.
*Required*: No
*Type*: Json
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`HttpsEndpoint`  <a name="cfn-cloudwatch-experiment-targetdefinition-httpsendpoint"></a>
Property description not available.
*Required*: No
*Type*: [HttpsEndpointDefinition](aws-properties-cloudwatch-experiment-httpsendpointdefinition.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
