---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-alert-sloalertcondition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Alert SloAlertCondition

What changes the alert's state. Specify exactly one of BurnRate and ErrorBudget.

## Syntax
<a name="aws-properties-cloudwatch-alert-sloalertcondition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-alert-sloalertcondition-syntax.json"></a>

```json
{
  "[BurnRate](#cfn-cloudwatch-alert-sloalertcondition-burnrate)" : {{SloBurnRateCondition}},
  "[ErrorBudget](#cfn-cloudwatch-alert-sloalertcondition-errorbudget)" : {{SloErrorBudgetCondition}}
}
```

### YAML
<a name="aws-properties-cloudwatch-alert-sloalertcondition-syntax.yaml"></a>

```yaml
  [BurnRate](#cfn-cloudwatch-alert-sloalertcondition-burnrate): {{
    SloBurnRateCondition}}
  [ErrorBudget](#cfn-cloudwatch-alert-sloalertcondition-errorbudget): {{
    SloErrorBudgetCondition}}
```

## Properties
<a name="aws-properties-cloudwatch-alert-sloalertcondition-properties"></a>

`BurnRate`  <a name="cfn-cloudwatch-alert-sloalertcondition-burnrate"></a>
Property description not available.
*Required*: No
*Type*: [SloBurnRateCondition](aws-properties-cloudwatch-alert-sloburnratecondition.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ErrorBudget`  <a name="cfn-cloudwatch-alert-sloalertcondition-errorbudget"></a>
Property description not available.
*Required*: No
*Type*: [SloErrorBudgetCondition](aws-properties-cloudwatch-alert-sloerrorbudgetcondition.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
