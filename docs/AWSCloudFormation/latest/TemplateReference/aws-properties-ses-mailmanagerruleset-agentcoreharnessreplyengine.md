---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-ses-mailmanagerruleset-agentcoreharnessreplyengine.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::SES::MailManagerRuleSet AgentCoreHarnessReplyEngine

<a name="aws-properties-ses-mailmanagerruleset-agentcoreharnessreplyengine-description"></a>The `AgentCoreHarnessReplyEngine` property type specifies Property description not available. for an [AWS::SES::MailManagerRuleSet](aws-resource-ses-mailmanagerruleset.md).

## Syntax
<a name="aws-properties-ses-mailmanagerruleset-agentcoreharnessreplyengine-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-ses-mailmanagerruleset-agentcoreharnessreplyengine-syntax.json"></a>

```json
{
  "[AgentHarnessArn](#cfn-ses-mailmanagerruleset-agentcoreharnessreplyengine-agentharnessarn)" : {{String}},
  "[HarnessQualifier](#cfn-ses-mailmanagerruleset-agentcoreharnessreplyengine-harnessqualifier)" : {{String}}
}
```

### YAML
<a name="aws-properties-ses-mailmanagerruleset-agentcoreharnessreplyengine-syntax.yaml"></a>

```yaml
  [AgentHarnessArn](#cfn-ses-mailmanagerruleset-agentcoreharnessreplyengine-agentharnessarn): {{String}}
  [HarnessQualifier](#cfn-ses-mailmanagerruleset-agentcoreharnessreplyengine-harnessqualifier): {{String}}
```

## Properties
<a name="aws-properties-ses-mailmanagerruleset-agentcoreharnessreplyengine-properties"></a>

`AgentHarnessArn`  <a name="cfn-ses-mailmanagerruleset-agentcoreharnessreplyengine-agentharnessarn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:harness/[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$`
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`HarnessQualifier`  <a name="cfn-ses-mailmanagerruleset-agentcoreharnessreplyengine-harnessqualifier"></a>
Property description not available.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z][a-zA-Z0-9_]{0,47}$`
*Minimum*: `1`
*Maximum*: `48`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
