---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-connect-evaluationform-evaluationformitemenablementsource.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Connect::EvaluationForm EvaluationFormItemEnablementSource

An enablement expression source item.

## Syntax
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementsource-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementsource-syntax.json"></a>

```json
{
  "[AiMetricsField](#cfn-connect-evaluationform-evaluationformitemenablementsource-aimetricsfield)" : {{String}},
  "[ContactAttributeKey](#cfn-connect-evaluationform-evaluationformitemenablementsource-contactattributekey)" : {{String}},
  "[ContactField](#cfn-connect-evaluationform-evaluationformitemenablementsource-contactfield)" : {{String}},
  "[EvaluationMetadataField](#cfn-connect-evaluationform-evaluationformitemenablementsource-evaluationmetadatafield)" : {{String}},
  "[RefId](#cfn-connect-evaluationform-evaluationformitemenablementsource-refid)" : {{String}},
  "[SegmentAttributeKey](#cfn-connect-evaluationform-evaluationformitemenablementsource-segmentattributekey)" : {{String}},
  "[Type](#cfn-connect-evaluationform-evaluationformitemenablementsource-type)" : {{String}}
}
```

### YAML
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementsource-syntax.yaml"></a>

```yaml
  [AiMetricsField](#cfn-connect-evaluationform-evaluationformitemenablementsource-aimetricsfield): {{String}}
  [ContactAttributeKey](#cfn-connect-evaluationform-evaluationformitemenablementsource-contactattributekey): {{String}}
  [ContactField](#cfn-connect-evaluationform-evaluationformitemenablementsource-contactfield): {{String}}
  [EvaluationMetadataField](#cfn-connect-evaluationform-evaluationformitemenablementsource-evaluationmetadatafield): {{String}}
  [RefId](#cfn-connect-evaluationform-evaluationformitemenablementsource-refid): {{String}}
  [SegmentAttributeKey](#cfn-connect-evaluationform-evaluationformitemenablementsource-segmentattributekey): {{String}}
  [Type](#cfn-connect-evaluationform-evaluationformitemenablementsource-type): {{String}}
```

## Properties
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementsource-properties"></a>

`AiMetricsField`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsource-aimetricsfield"></a>
The AI metrics field to use as the source. Use when `Type` is `AI_METRICS`.
*Required*: No
*Type*: String
*Allowed values*: `AI_SESSION_IS_HANDED_OFF | AI_SESSION_SELF_SERVICE_DURATION | AI_SESSION_GOAL_SUCCESS_RATE | AI_SESSION_COMPLETENESS_SCORE | AI_SESSION_FAITHFULNESS_SCORE | AI_AGENT_MAX_PROMPT_LATENCY | AI_AGENT_INVOCATION_SUCCESS | AI_AGENT_GOAL_SUCCESS | AI_TOOL_MAX_LATENCY | AI_TOOL_SELECTION_ACCURACY | AI_TOOL_PARAMETER_ACCURACY | AI_TOOL_UTILIZATION_ACCURACY`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ContactAttributeKey`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsource-contactattributekey"></a>
The key of the contact attribute to use as the source. Use when `Type` is `CONTACT`.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `32767`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ContactField`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsource-contactfield"></a>
The contact field to use as the source, such as `CHANNEL`, `QUEUE_ARN`, `OVERALL_CUSTOMER_SENTIMENT_SCORE`, or `RECORDING_MEDIA_STREAM_TYPES`. Use when `Type` is `CONTACT`.
*Required*: No
*Type*: String
*Allowed values*: `CATEGORIES | AGENT_ARN | QUEUE_ARN | ROUTING_PROFILE_ARN | CHANNEL | INITIATION_METHOD | IS_QUEUED | OVERALL_CUSTOMER_SENTIMENT_SCORE | OVERALL_AGENT_SENTIMENT_SCORE | CUSTOMER_SENTIMENT_SCORE_WITHOUT_AGENT | CUSTOMER_SENTIMENT_SCORE_WITH_AGENT | NON_TALK_TIME | NON_TALK_TIME_PERCENTAGE | NUMBER_OF_INTERRUPTIONS | CONTACT_DURATION | AGENT_INTERACTION_DURATION | CUSTOMER_HOLD_TIME | LONGEST_HOLD_DURATION | NUMBER_OF_HOLDS | AGENT_INTERACTION_AND_HOLD_DURATION | RECORDING_MEDIA_STREAM_TYPES`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EvaluationMetadataField`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsource-evaluationmetadatafield"></a>
The evaluation metadata field to use as the source. Use when `Type` is `EVALUATION_METADATA`.
*Required*: No
*Type*: String
*Allowed values*: `EVALUATION_TYPE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RefId`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsource-refid"></a>
A referenceId of the source item. Use when `Type` is `QUESTION_REF_ID`.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z0-9._-]{1,40}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SegmentAttributeKey`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsource-segmentattributekey"></a>
The key of the contact segment attribute to use as the source. Use when `Type` is `CONTACT`.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `128`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Type`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsource-type"></a>
A type of source item. Valid values:
+ `QUESTION_REF_ID` - The answer to another question in the evaluation form.
+ `CONTACT` - Data from the evaluated contact.
+ `EVALUATION_METADATA` - Metadata of the evaluation, such as the evaluation type.
+ `AI_METRICS` - Metrics about AI agents, AI sessions, and AI tools on the contact.
*Required*: Yes
*Type*: String
*Allowed values*: `QUESTION_REF_ID | CONTACT | EVALUATION_METADATA | AI_METRICS`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
