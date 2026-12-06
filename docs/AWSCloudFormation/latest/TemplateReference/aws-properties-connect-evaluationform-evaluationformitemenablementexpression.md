---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-connect-evaluationform-evaluationformitemenablementexpression.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Connect::EvaluationForm EvaluationFormItemEnablementExpression

An expression that defines a basic building block of conditional enablement.

## Syntax
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementexpression-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementexpression-syntax.json"></a>

```json
{
  "[Comparator](#cfn-connect-evaluationform-evaluationformitemenablementexpression-comparator)" : {{String}},
  "[Source](#cfn-connect-evaluationform-evaluationformitemenablementexpression-source)" : {{EvaluationFormItemEnablementSource}},
  "[Values](#cfn-connect-evaluationform-evaluationformitemenablementexpression-values)" : {{[ EvaluationFormItemEnablementSourceValue, ... ]}}
}
```

### YAML
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementexpression-syntax.yaml"></a>

```yaml
  [Comparator](#cfn-connect-evaluationform-evaluationformitemenablementexpression-comparator): {{String}}
  [Source](#cfn-connect-evaluationform-evaluationformitemenablementexpression-source): {{
    EvaluationFormItemEnablementSource}}
  [Values](#cfn-connect-evaluationform-evaluationformitemenablementexpression-values): {{
    - EvaluationFormItemEnablementSourceValue}}
```

## Properties
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementexpression-properties"></a>

`Comparator`  <a name="cfn-connect-evaluationform-evaluationformitemenablementexpression-comparator"></a>
A comparator to be used against a list of values. `IN`, `NOT_IN`, `ALL_IN`, and `EXACT` compare sets of values. `GREATER_THAN`, `LESS_THAN`, `GREATER_THAN_OR_EQUAL_TO`, and `LESS_THAN_OR_EQUAL_TO` compare a single numeric or date and time value. `EQUAL_TO` and `NOT_EQUAL_TO` compare a single value.
*Required*: Yes
*Type*: String
*Allowed values*: `IN | NOT_IN | ALL_IN | EXACT | GREATER_THAN | LESS_THAN | GREATER_THAN_OR_EQUAL_TO | LESS_THAN_OR_EQUAL_TO | EQUAL_TO | NOT_EQUAL_TO`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Source`  <a name="cfn-connect-evaluationform-evaluationformitemenablementexpression-source"></a>
A source item of enablement expression.
*Required*: Yes
*Type*: [EvaluationFormItemEnablementSource](aws-properties-connect-evaluationform-evaluationformitemenablementsource.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Values`  <a name="cfn-connect-evaluationform-evaluationformitemenablementexpression-values"></a>
A list of values from source item.
*Required*: Yes
*Type*: Array of [EvaluationFormItemEnablementSourceValue](aws-properties-connect-evaluationform-evaluationformitemenablementsourcevalue.md)
*Minimum*: `1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
