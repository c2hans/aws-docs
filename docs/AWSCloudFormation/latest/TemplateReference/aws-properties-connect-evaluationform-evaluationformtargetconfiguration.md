---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-connect-evaluationform-evaluationformtargetconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Connect::EvaluationForm EvaluationFormTargetConfiguration

Configuration that specifies the target for an evaluation form.

## Syntax
<a name="aws-properties-connect-evaluationform-evaluationformtargetconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-connect-evaluationform-evaluationformtargetconfiguration-syntax.json"></a>

```json
{
  "[AutomatedParticipantRole](#cfn-connect-evaluationform-evaluationformtargetconfiguration-automatedparticipantrole)" : {{String}},
  "[ContactInteractionType](#cfn-connect-evaluationform-evaluationformtargetconfiguration-contactinteractiontype)" : {{String}}
}
```

### YAML
<a name="aws-properties-connect-evaluationform-evaluationformtargetconfiguration-syntax.yaml"></a>

```yaml
  [AutomatedParticipantRole](#cfn-connect-evaluationform-evaluationformtargetconfiguration-automatedparticipantrole): {{String}}
  [ContactInteractionType](#cfn-connect-evaluationform-evaluationformtargetconfiguration-contactinteractiontype): {{String}}
```

## Properties
<a name="aws-properties-connect-evaluationform-evaluationformtargetconfiguration-properties"></a>

`AutomatedParticipantRole`  <a name="cfn-connect-evaluationform-evaluationformtargetconfiguration-automatedparticipantrole"></a>
The role of the automated participant that this evaluation form targets. This applies when the `ContactInteractionType` is `AUTOMATED`, and identifies which automated participant the evaluation is for, such as an Amazon Lex bot (`LEX_BOT`), an AI agent (`AI_AGENT`), or the system (`SYSTEM`).
*Required*: No
*Type*: String
*Allowed values*: `LEX_BOT | AI_AGENT | SYSTEM`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ContactInteractionType`  <a name="cfn-connect-evaluationform-evaluationformtargetconfiguration-contactinteractiontype"></a>
The contact interaction type for this evaluation form.
*Required*: Yes
*Type*: String
*Allowed values*: `AGENT | AUTOMATED | CUSTOMER`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
