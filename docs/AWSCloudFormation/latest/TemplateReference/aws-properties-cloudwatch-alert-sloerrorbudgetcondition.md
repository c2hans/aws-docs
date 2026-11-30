---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-alert-sloerrorbudgetcondition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Alert SloErrorBudgetCondition

An error-budget condition on the share of the error budget used over the SLO's window, from 0 to 1. Specify at least one of WarningThreshold and CriticalThreshold. Each is breached at or above its value. A CriticalThreshold of 1 is breached when the SLO misses its target.

## Syntax
<a name="aws-properties-cloudwatch-alert-sloerrorbudgetcondition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-alert-sloerrorbudgetcondition-syntax.json"></a>

```json
{
  "[CriticalThreshold](#cfn-cloudwatch-alert-sloerrorbudgetcondition-criticalthreshold)" : {{Number}},
  "[WarningThreshold](#cfn-cloudwatch-alert-sloerrorbudgetcondition-warningthreshold)" : {{Number}}
}
```

### YAML
<a name="aws-properties-cloudwatch-alert-sloerrorbudgetcondition-syntax.yaml"></a>

```yaml
  [CriticalThreshold](#cfn-cloudwatch-alert-sloerrorbudgetcondition-criticalthreshold): {{Number}}
  [WarningThreshold](#cfn-cloudwatch-alert-sloerrorbudgetcondition-warningthreshold): {{Number}}
```

## Properties
<a name="aws-properties-cloudwatch-alert-sloerrorbudgetcondition-properties"></a>

`CriticalThreshold`  <a name="cfn-cloudwatch-alert-sloerrorbudgetcondition-criticalthreshold"></a>
The alert is CRITICAL when the used share reaches this value. Greater than 0, at most 1, and greater than WarningThreshold when both are set.
*Required*: No
*Type*: Number
*Maximum*: `1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`WarningThreshold`  <a name="cfn-cloudwatch-alert-sloerrorbudgetcondition-warningthreshold"></a>
The alert is WARNING when the used share reaches this value. Greater than 0, at most 1.
*Required*: No
*Type*: Number
*Maximum*: `1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
