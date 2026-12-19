---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-connect-rule-autoevaluationparticipantselection.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Connect::Rule AutoEvaluationParticipantSelection

Specifies which automated participants in a contact to evaluate with an automated evaluation.

## Syntax
<a name="aws-properties-connect-rule-autoevaluationparticipantselection-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-connect-rule-autoevaluationparticipantselection-syntax.json"></a>

```json
{
  "[ParticipantIdentifiers](#cfn-connect-rule-autoevaluationparticipantselection-participantidentifiers)" : {{[ String, ... ]}},
  "[ParticipantType](#cfn-connect-rule-autoevaluationparticipantselection-participanttype)" : {{String}},
  "[SelectionMode](#cfn-connect-rule-autoevaluationparticipantselection-selectionmode)" : {{String}}
}
```

### YAML
<a name="aws-properties-connect-rule-autoevaluationparticipantselection-syntax.yaml"></a>

```yaml
  [ParticipantIdentifiers](#cfn-connect-rule-autoevaluationparticipantselection-participantidentifiers): {{
    - String}}
  [ParticipantType](#cfn-connect-rule-autoevaluationparticipantselection-participanttype): {{String}}
  [SelectionMode](#cfn-connect-rule-autoevaluationparticipantselection-selectionmode): {{String}}
```

## Properties
<a name="aws-properties-connect-rule-autoevaluationparticipantselection-properties"></a>

`ParticipantIdentifiers`  <a name="cfn-connect-rule-autoevaluationparticipantselection-participantidentifiers"></a>
The identifiers of the participants to evaluate. Each entry can be a resource ID or an ARN of an AI agent or an Amazon Lex bot alias; version qualifiers are ignored. This field is required when `SelectionMode` is `SPECIFIC`, and is not supported when `SelectionMode` is `ALL`.
*Required*: No
*Type*: Array of String
*Minimum*: `1`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ParticipantType`  <a name="cfn-connect-rule-autoevaluationparticipantselection-participanttype"></a>
The type of automated participant to evaluate. If the evaluation form specifies an automated participant role, this value must match it.
*Required*: Yes
*Type*: String
*Allowed values*: `AI_AGENT | LEX_BOT`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SelectionMode`  <a name="cfn-connect-rule-autoevaluationparticipantselection-selectionmode"></a>
Whether to evaluate all participants of the specified type in the contact (`ALL`) or only the participants listed in `ParticipantIdentifiers` (`SPECIFIC`).
*Required*: Yes
*Type*: String
*Allowed values*: `ALL | SPECIFIC`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
