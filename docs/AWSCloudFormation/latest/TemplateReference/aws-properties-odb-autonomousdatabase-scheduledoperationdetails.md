---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-scheduledoperationdetails.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase ScheduledOperationDetails

The scheduled start and stop times for an Autonomous Database on a specific day of the week.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-scheduledoperationdetails-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-scheduledoperationdetails-syntax.json"></a>

```json
{
  "[DayOfWeek](#cfn-odb-autonomousdatabase-scheduledoperationdetails-dayofweek)" : {{String}},
  "[ScheduledStartTime](#cfn-odb-autonomousdatabase-scheduledoperationdetails-scheduledstarttime)" : {{String}},
  "[ScheduledStopTime](#cfn-odb-autonomousdatabase-scheduledoperationdetails-scheduledstoptime)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-scheduledoperationdetails-syntax.yaml"></a>

```yaml
  [DayOfWeek](#cfn-odb-autonomousdatabase-scheduledoperationdetails-dayofweek): {{String}}
  [ScheduledStartTime](#cfn-odb-autonomousdatabase-scheduledoperationdetails-scheduledstarttime): {{String}}
  [ScheduledStopTime](#cfn-odb-autonomousdatabase-scheduledoperationdetails-scheduledstoptime): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-scheduledoperationdetails-properties"></a>

`DayOfWeek`  <a name="cfn-odb-autonomousdatabase-scheduledoperationdetails-dayofweek"></a>
The day of the week on which the scheduled operation occurs.
*Required*: Yes
*Type*: String
*Allowed values*: `MONDAY | TUESDAY | WEDNESDAY | THURSDAY | FRIDAY | SATURDAY | SUNDAY`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ScheduledStartTime`  <a name="cfn-odb-autonomousdatabase-scheduledoperationdetails-scheduledstarttime"></a>
The scheduled start time for the Autonomous Database, in UTC.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ScheduledStopTime`  <a name="cfn-odb-autonomousdatabase-scheduledoperationdetails-scheduledstoptime"></a>
The scheduled stop time for the Autonomous Database, in UTC.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
