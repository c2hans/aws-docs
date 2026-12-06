---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-connect-evaluationform-evaluationformitemenablementsourcevalue.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Connect::EvaluationForm EvaluationFormItemEnablementSourceValue

An enablement expression source value. Provide only the value member that matches the specified `Type`.

## Syntax
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementsourcevalue-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementsourcevalue-syntax.json"></a>

```json
{
  "[BooleanValue](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-booleanvalue)" : {{Boolean}},
  "[NumericValue](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-numericvalue)" : {{Number}},
  "[RefId](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-refid)" : {{String}},
  "[StringValue](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-stringvalue)" : {{String}},
  "[Type](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-type)" : {{String}}
}
```

### YAML
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementsourcevalue-syntax.yaml"></a>

```yaml
  [BooleanValue](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-booleanvalue): {{
    Boolean}}
  [NumericValue](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-numericvalue): {{Number}}
  [RefId](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-refid): {{String}}
  [StringValue](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-stringvalue): {{
    String}}
  [Type](#cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-type): {{String}}
```

## Properties
<a name="aws-properties-connect-evaluationform-evaluationformitemenablementsourcevalue-properties"></a>

`BooleanValue`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-booleanvalue"></a>
A Boolean value to compare against the source. Use when `Type` is `BOOLEAN_VALUE`.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`NumericValue`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-numericvalue"></a>
A numeric value to compare against the source. Use when `Type` is `NUMERIC_VALUE`.
*Required*: No
*Type*: Number
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RefId`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-refid"></a>
A referenceId of the source value. Use when `Type` is `OPTION_REF_ID`.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z0-9._-]{1,40}$`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StringValue`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-stringvalue"></a>
A string value to compare against the source. Use when `Type` is `STRING_VALUE`.
*Required*: No
*Type*: String
*Minimum*: `0`
*Maximum*: `512`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Type`  <a name="cfn-connect-evaluationform-evaluationformitemenablementsourcevalue-type"></a>
A type of source item value. Valid values: `OPTION_REF_ID` \| `STRING_VALUE` \| `NUMERIC_VALUE` \| `BOOLEAN_VALUE` \| `DATETIME_VALUE`.
*Required*: No
*Type*: String
*Allowed values*: `OPTION_REF_ID | STRING_VALUE | NUMERIC_VALUE | BOOLEAN_VALUE`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
