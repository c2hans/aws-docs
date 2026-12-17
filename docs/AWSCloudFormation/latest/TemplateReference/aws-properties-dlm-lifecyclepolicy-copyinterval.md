---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-dlm-lifecyclepolicy-copyinterval.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DLM::LifecyclePolicy CopyInterval

**[MultiAvailabilityZone policies only]** Specifies the interval at which the policy copies snapshots to the destination Regions.

## Syntax
<a name="aws-properties-dlm-lifecyclepolicy-copyinterval-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-dlm-lifecyclepolicy-copyinterval-syntax.json"></a>

```json
{
  "[Interval](#cfn-dlm-lifecyclepolicy-copyinterval-interval)" : {{Integer}},
  "[IntervalUnit](#cfn-dlm-lifecyclepolicy-copyinterval-intervalunit)" : {{String}}
}
```

### YAML
<a name="aws-properties-dlm-lifecyclepolicy-copyinterval-syntax.yaml"></a>

```yaml
  [Interval](#cfn-dlm-lifecyclepolicy-copyinterval-interval): {{Integer}}
  [IntervalUnit](#cfn-dlm-lifecyclepolicy-copyinterval-intervalunit): {{String}}
```

## Properties
<a name="aws-properties-dlm-lifecyclepolicy-copyinterval-properties"></a>

`Interval`  <a name="cfn-dlm-lifecyclepolicy-copyinterval-interval"></a>
The interval between copies, in the unit that you specify for `IntervalUnit`.
*Required*: Yes
*Type*: Integer
*Minimum*: `1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IntervalUnit`  <a name="cfn-dlm-lifecyclepolicy-copyinterval-intervalunit"></a>
The unit of time for the copy interval.
+ `HOURS`; The interval is specified in hours.
+ `DAYS`; The interval is specified in days.
*Required*: Yes
*Type*: String
*Allowed values*: `HOURS | DAYS`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
