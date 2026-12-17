---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-ses-mailmanagerruleset-agentcoreruntimereplyengine.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::SES::MailManagerRuleSet AgentCoreRuntimeReplyEngine

<a name="aws-properties-ses-mailmanagerruleset-agentcoreruntimereplyengine-description"></a>The `AgentCoreRuntimeReplyEngine` property type specifies Property description not available. for an [AWS::SES::MailManagerRuleSet](aws-resource-ses-mailmanagerruleset.md).

## Syntax
<a name="aws-properties-ses-mailmanagerruleset-agentcoreruntimereplyengine-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-ses-mailmanagerruleset-agentcoreruntimereplyengine-syntax.json"></a>

```json
{
  "[AgentRuntimeArn](#cfn-ses-mailmanagerruleset-agentcoreruntimereplyengine-agentruntimearn)" : {{String}},
  "[RuntimeQualifier](#cfn-ses-mailmanagerruleset-agentcoreruntimereplyengine-runtimequalifier)" : {{String}}
}
```

### YAML
<a name="aws-properties-ses-mailmanagerruleset-agentcoreruntimereplyengine-syntax.yaml"></a>

```yaml
  [AgentRuntimeArn](#cfn-ses-mailmanagerruleset-agentcoreruntimereplyengine-agentruntimearn): {{String}}
  [RuntimeQualifier](#cfn-ses-mailmanagerruleset-agentcoreruntimereplyengine-runtimequalifier): {{String}}
```

## Properties
<a name="aws-properties-ses-mailmanagerruleset-agentcoreruntimereplyengine-properties"></a>

`AgentRuntimeArn`  <a name="cfn-ses-mailmanagerruleset-agentcoreruntimereplyengine-agentruntimearn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z0-9_-]+$`
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RuntimeQualifier`  <a name="cfn-ses-mailmanagerruleset-agentcoreruntimereplyengine-runtimequalifier"></a>
Property description not available.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z0-9_-]+$`
*Minimum*: `1`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
