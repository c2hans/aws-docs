---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-connect-rule-submitautoevaluationaction.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Connect::Rule SubmitAutoEvaluationAction

<a name="aws-properties-connect-rule-submitautoevaluationaction-description"></a>The `SubmitAutoEvaluationAction` property type specifies Property description not available. for an [AWS::Connect::Rule](aws-resource-connect-rule.md).

## Syntax
<a name="aws-properties-connect-rule-submitautoevaluationaction-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-connect-rule-submitautoevaluationaction-syntax.json"></a>

```json
{
  "[EvaluationFormArn](#cfn-connect-rule-submitautoevaluationaction-evaluationformarn)" : {{String}},
  "[ParticipantSelection](#cfn-connect-rule-submitautoevaluationaction-participantselection)" : {{AutoEvaluationParticipantSelection}}
}
```

### YAML
<a name="aws-properties-connect-rule-submitautoevaluationaction-syntax.yaml"></a>

```yaml
  [EvaluationFormArn](#cfn-connect-rule-submitautoevaluationaction-evaluationformarn): {{String}}
  [ParticipantSelection](#cfn-connect-rule-submitautoevaluationaction-participantselection): {{
    AutoEvaluationParticipantSelection}}
```

## Properties
<a name="aws-properties-connect-rule-submitautoevaluationaction-properties"></a>

`EvaluationFormArn`  <a name="cfn-connect-rule-submitautoevaluationaction-evaluationformarn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^$|arn:aws[-a-z0-9]*:connect:[-a-z0-9]*:[0-9]{12}:instance/[-a-zA-Z0-9]*/evaluation-form/[-a-zA-Z0-9]*$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ParticipantSelection`  <a name="cfn-connect-rule-submitautoevaluationaction-participantselection"></a>
Property description not available.
*Required*: No
*Type*: [AutoEvaluationParticipantSelection](aws-properties-connect-rule-autoevaluationparticipantselection.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
