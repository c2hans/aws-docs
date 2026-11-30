---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-cloudwatch-alert-sloburnratecondition.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::CloudWatch::Alert SloBurnRateCondition

A burn-rate condition. With one window, the burn rate over WindowMinutes is compared with the thresholds. With ShortWindowMinutes as well, the lower of the two burn rates is compared, so the alert changes state only when both windows breach. Specify at least one of WarningThreshold and CriticalThreshold. Each is breached at or above its value.

## Syntax
<a name="aws-properties-cloudwatch-alert-sloburnratecondition-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-cloudwatch-alert-sloburnratecondition-syntax.json"></a>

```json
{
  "[CriticalThreshold](#cfn-cloudwatch-alert-sloburnratecondition-criticalthreshold)" : {{Number}},
  "[ShortWindowMinutes](#cfn-cloudwatch-alert-sloburnratecondition-shortwindowminutes)" : {{Integer}},
  "[WarningThreshold](#cfn-cloudwatch-alert-sloburnratecondition-warningthreshold)" : {{Number}},
  "[WindowMinutes](#cfn-cloudwatch-alert-sloburnratecondition-windowminutes)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-cloudwatch-alert-sloburnratecondition-syntax.yaml"></a>

```yaml
  [CriticalThreshold](#cfn-cloudwatch-alert-sloburnratecondition-criticalthreshold): {{Number}}
  [ShortWindowMinutes](#cfn-cloudwatch-alert-sloburnratecondition-shortwindowminutes): {{Integer}}
  [WarningThreshold](#cfn-cloudwatch-alert-sloburnratecondition-warningthreshold): {{Number}}
  [WindowMinutes](#cfn-cloudwatch-alert-sloburnratecondition-windowminutes): {{Integer}}
```

## Properties
<a name="aws-properties-cloudwatch-alert-sloburnratecondition-properties"></a>

`CriticalThreshold`  <a name="cfn-cloudwatch-alert-sloburnratecondition-criticalthreshold"></a>
The alert is CRITICAL when the burn rate reaches this multiple of the sustainable rate. Greater than 0, and greater than WarningThreshold when both are set.
*Required*: No
*Type*: Number
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ShortWindowMinutes`  <a name="cfn-cloudwatch-alert-sloburnratecondition-shortwindowminutes"></a>
The short window of a pair, in minutes. A multiple of 5, from 5 through 10080, and shorter than WindowMinutes. Omit for a single window. Recommended pairs: 60/5, 360/30, 1440/60 and 4320/360.
*Required*: No
*Type*: Integer
*Minimum*: `5`
*Maximum*: `10080`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`WarningThreshold`  <a name="cfn-cloudwatch-alert-sloburnratecondition-warningthreshold"></a>
The alert is WARNING when the burn rate reaches this multiple of the sustainable rate. Greater than 0.
*Required*: No
*Type*: Number
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`WindowMinutes`  <a name="cfn-cloudwatch-alert-sloburnratecondition-windowminutes"></a>
The burn-rate window, in minutes. A multiple of 5, from 5 through 10080 (7 days). WindowMinutes x 60 must be at least Evaluation IntervalSeconds.
*Required*: Yes
*Type*: Integer
*Minimum*: `5`
*Maximum*: `10080`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
