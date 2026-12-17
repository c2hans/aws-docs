---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-connect-evaluationform-numericquestionpropertyvalueautomation.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Connect::EvaluationForm NumericQuestionPropertyValueAutomation

Information about the property value used in automation of a numeric questions.

## Syntax
<a name="aws-properties-connect-evaluationform-numericquestionpropertyvalueautomation-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-connect-evaluationform-numericquestionpropertyvalueautomation-syntax.json"></a>

```json
{
  "[Label](#cfn-connect-evaluationform-numericquestionpropertyvalueautomation-label)" : {{String}}
}
```

### YAML
<a name="aws-properties-connect-evaluationform-numericquestionpropertyvalueautomation-syntax.yaml"></a>

```yaml
  [Label](#cfn-connect-evaluationform-numericquestionpropertyvalueautomation-label): {{String}}
```

## Properties
<a name="aws-properties-connect-evaluationform-numericquestionpropertyvalueautomation-properties"></a>

`Label`  <a name="cfn-connect-evaluationform-numericquestionpropertyvalueautomation-label"></a>
The property label of the automation.
*Required*: Yes
*Type*: String
*Allowed values*: `OVERALL_CUSTOMER_SENTIMENT_SCORE | OVERALL_AGENT_SENTIMENT_SCORE | NON_TALK_TIME | NON_TALK_TIME_PERCENTAGE | NUMBER_OF_INTERRUPTIONS | CONTACT_DURATION | AGENT_INTERACTION_DURATION | CUSTOMER_HOLD_TIME | LONGEST_HOLD_DURATION | NUMBER_OF_HOLDS | AGENT_INTERACTION_AND_HOLD_DURATION | CUSTOMER_SENTIMENT_SCORE_WITHOUT_AGENT | CUSTOMER_SENTIMENT_SCORE_WITH_AGENT | AI_SESSION_SELF_SERVICE_DURATION | AI_SESSION_GOAL_SUCCESS_RATE | AI_SESSION_COMPLETENESS_SCORE | AI_SESSION_FAITHFULNESS_SCORE | AI_AGENT_MAX_PROMPT_LATENCY | AI_TOOL_MAX_LATENCY | AI_TOOL_SELECTION_ACCURACY | AI_TOOL_PARAMETER_ACCURACY | AI_TOOL_UTILIZATION_ACCURACY | AI_AGENT_CONVERSATION_TURNS | AI_AGENT_CONTEXT_FIDELITY_SCORE | LEX_BOT_INTENTS_SUCCESS_RATE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
