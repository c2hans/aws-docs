---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-ses-mailmanagerruleset-replyaction.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::SES::MailManagerRuleSet ReplyAction

<a name="aws-properties-ses-mailmanagerruleset-replyaction-description"></a>The `ReplyAction` property type specifies Property description not available. for an [AWS::SES::MailManagerRuleSet](aws-resource-ses-mailmanagerruleset.md).

## Syntax
<a name="aws-properties-ses-mailmanagerruleset-replyaction-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-ses-mailmanagerruleset-replyaction-syntax.json"></a>

```json
{
  "[ActionFailurePolicy](#cfn-ses-mailmanagerruleset-replyaction-actionfailurepolicy)" : {{String}},
  "[ConfigurationSetName](#cfn-ses-mailmanagerruleset-replyaction-configurationsetname)" : {{String}},
  "[Engine](#cfn-ses-mailmanagerruleset-replyaction-engine)" : {{ReplyEngine}},
  "[FromEmailAddress](#cfn-ses-mailmanagerruleset-replyaction-fromemailaddress)" : {{String}},
  "[RetryTimeMinutes](#cfn-ses-mailmanagerruleset-replyaction-retrytimeminutes)" : {{Integer}},
  "[RoleArn](#cfn-ses-mailmanagerruleset-replyaction-rolearn)" : {{String}}
}
```

### YAML
<a name="aws-properties-ses-mailmanagerruleset-replyaction-syntax.yaml"></a>

```yaml
  [ActionFailurePolicy](#cfn-ses-mailmanagerruleset-replyaction-actionfailurepolicy): {{String}}
  [ConfigurationSetName](#cfn-ses-mailmanagerruleset-replyaction-configurationsetname): {{String}}
  [Engine](#cfn-ses-mailmanagerruleset-replyaction-engine): {{
    ReplyEngine}}
  [FromEmailAddress](#cfn-ses-mailmanagerruleset-replyaction-fromemailaddress): {{String}}
  [RetryTimeMinutes](#cfn-ses-mailmanagerruleset-replyaction-retrytimeminutes): {{Integer}}
  [RoleArn](#cfn-ses-mailmanagerruleset-replyaction-rolearn): {{String}}
```

## Properties
<a name="aws-properties-ses-mailmanagerruleset-replyaction-properties"></a>

`ActionFailurePolicy`  <a name="cfn-ses-mailmanagerruleset-replyaction-actionfailurepolicy"></a>
Property description not available.
*Required*: No
*Type*: String
*Allowed values*: `CONTINUE | DROP`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ConfigurationSetName`  <a name="cfn-ses-mailmanagerruleset-replyaction-configurationsetname"></a>
Property description not available.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z0-9_-]+$`
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Engine`  <a name="cfn-ses-mailmanagerruleset-replyaction-engine"></a>
Property description not available.
*Required*: Yes
*Type*: [ReplyEngine](aws-properties-ses-mailmanagerruleset-replyengine.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`FromEmailAddress`  <a name="cfn-ses-mailmanagerruleset-replyaction-fromemailaddress"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^[^\r\n]*$`
*Minimum*: `1`
*Maximum*: `998`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RetryTimeMinutes`  <a name="cfn-ses-mailmanagerruleset-replyaction-retrytimeminutes"></a>
Property description not available.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `2160`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RoleArn`  <a name="cfn-ses-mailmanagerruleset-replyaction-rolearn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9:_/+=,@.#-]+$`
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
