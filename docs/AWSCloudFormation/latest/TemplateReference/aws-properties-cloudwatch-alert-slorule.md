---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-alert-slorule.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Alert SloRule

A rule on the burn rate or the error budget of a service level objective (SLO) in the same space as the alert.

## Syntax
<a name="aws-properties-cloudwatch-alert-slorule-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-alert-slorule-syntax.json"></a>

```json
{
  "[Condition](#cfn-cloudwatch-alert-slorule-condition)" : {{SloAlertCondition}},
  "[Evaluation](#cfn-cloudwatch-alert-slorule-evaluation)" : {{SloEvaluation}},
  "[NoData](#cfn-cloudwatch-alert-slorule-nodata)" : {{NoData}},
  "[SloId](#cfn-cloudwatch-alert-slorule-sloid)" : {{String}}
}
```

### YAML
<a name="aws-properties-cloudwatch-alert-slorule-syntax.yaml"></a>

```yaml
  [Condition](#cfn-cloudwatch-alert-slorule-condition): {{
    SloAlertCondition}}
  [Evaluation](#cfn-cloudwatch-alert-slorule-evaluation): {{
    SloEvaluation}}
  [NoData](#cfn-cloudwatch-alert-slorule-nodata): {{
    NoData}}
  [SloId](#cfn-cloudwatch-alert-slorule-sloid): {{String}}
```

## Properties
<a name="aws-properties-cloudwatch-alert-slorule-properties"></a>

`Condition`  <a name="cfn-cloudwatch-alert-slorule-condition"></a>
Property description not available.
*Required*: Yes
*Type*: [SloAlertCondition](aws-properties-cloudwatch-alert-sloalertcondition.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Evaluation`  <a name="cfn-cloudwatch-alert-slorule-evaluation"></a>
Property description not available.
*Required*: Yes
*Type*: [SloEvaluation](aws-properties-cloudwatch-alert-sloevaluation.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`NoData`  <a name="cfn-cloudwatch-alert-slorule-nodata"></a>
Property description not available.
*Required*: No
*Type*: [NoData](aws-properties-cloudwatch-alert-nodata.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SloId`  <a name="cfn-cloudwatch-alert-slorule-sloid"></a>
The ID of the SLO. It must be in the same space as the alert.
*Required*: Yes
*Type*: String
*Pattern*: `^[0-9a-f]{32}$`
*Minimum*: `32`
*Maximum*: `32`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
