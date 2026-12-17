---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-longtermbackupschedule.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase LongTermBackupSchedule

The long-term backup schedule for an Autonomous Database.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-longtermbackupschedule-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-longtermbackupschedule-syntax.json"></a>

```json
{
  "[IsDisabled](#cfn-odb-autonomousdatabase-longtermbackupschedule-isdisabled)" : {{Boolean}},
  "[RepeatCadence](#cfn-odb-autonomousdatabase-longtermbackupschedule-repeatcadence)" : {{String}},
  "[RetentionPeriodInDays](#cfn-odb-autonomousdatabase-longtermbackupschedule-retentionperiodindays)" : {{Integer}},
  "[TimeOfBackup](#cfn-odb-autonomousdatabase-longtermbackupschedule-timeofbackup)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-longtermbackupschedule-syntax.yaml"></a>

```yaml
  [IsDisabled](#cfn-odb-autonomousdatabase-longtermbackupschedule-isdisabled): {{Boolean}}
  [RepeatCadence](#cfn-odb-autonomousdatabase-longtermbackupschedule-repeatcadence): {{String}}
  [RetentionPeriodInDays](#cfn-odb-autonomousdatabase-longtermbackupschedule-retentionperiodindays): {{Integer}}
  [TimeOfBackup](#cfn-odb-autonomousdatabase-longtermbackupschedule-timeofbackup): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-longtermbackupschedule-properties"></a>

`IsDisabled`  <a name="cfn-odb-autonomousdatabase-longtermbackupschedule-isdisabled"></a>
Indicates whether the long-term backup schedule is disabled.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RepeatCadence`  <a name="cfn-odb-autonomousdatabase-longtermbackupschedule-repeatcadence"></a>
The cadence at which long-term backups are taken.
*Required*: No
*Type*: String
*Allowed values*: `ONE_TIME | WEEKLY | MONTHLY | YEARLY`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RetentionPeriodInDays`  <a name="cfn-odb-autonomousdatabase-longtermbackupschedule-retentionperiodindays"></a>
The retention period, in days, for long-term backups.
*Required*: No
*Type*: Integer
*Minimum*: `90`
*Maximum*: `3650`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TimeOfBackup`  <a name="cfn-odb-autonomousdatabase-longtermbackupschedule-timeofbackup"></a>
The date and time at which the long-term backup is taken.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
