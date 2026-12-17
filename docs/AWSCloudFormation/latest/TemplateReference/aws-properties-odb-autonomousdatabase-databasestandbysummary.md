---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-databasestandbysummary.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase DatabaseStandbySummary

A summary of a standby Autonomous Database in an Oracle Data Guard configuration.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-databasestandbysummary-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-databasestandbysummary-syntax.json"></a>

```json
{
  "[LagTimeInSeconds](#cfn-odb-autonomousdatabase-databasestandbysummary-lagtimeinseconds)" : {{Integer}},
  "[Status](#cfn-odb-autonomousdatabase-databasestandbysummary-status)" : {{String}},
  "[StatusReason](#cfn-odb-autonomousdatabase-databasestandbysummary-statusreason)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-databasestandbysummary-syntax.yaml"></a>

```yaml
  [LagTimeInSeconds](#cfn-odb-autonomousdatabase-databasestandbysummary-lagtimeinseconds): {{Integer}}
  [Status](#cfn-odb-autonomousdatabase-databasestandbysummary-status): {{String}}
  [StatusReason](#cfn-odb-autonomousdatabase-databasestandbysummary-statusreason): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-databasestandbysummary-properties"></a>

`LagTimeInSeconds`  <a name="cfn-odb-autonomousdatabase-databasestandbysummary-lagtimeinseconds"></a>
The time lag, in seconds, between the standby database and the primary database.
*Required*: No
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Status`  <a name="cfn-odb-autonomousdatabase-databasestandbysummary-status"></a>
The current status of the standby Autonomous Database.
*Required*: No
*Type*: String
*Allowed values*: `AVAILABLE | FAILED | PROVISIONING | TERMINATED | TERMINATING | UPDATING | MAINTENANCE_IN_PROGRESS | STOPPING | STOPPED | STARTING | UNAVAILABLE | RESTORE_IN_PROGRESS | RESTORE_FAILED | BACKUP_IN_PROGRESS | SCALE_IN_PROGRESS | AVAILABLE_NEEDS_ATTENTION | RESTARTING | RECREATING | ROLE_CHANGE_IN_PROGRESS | UPGRADING | INACCESSIBLE | STANDBY`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StatusReason`  <a name="cfn-odb-autonomousdatabase-databasestandbysummary-statusreason"></a>
Additional information about the current status of the standby Autonomous Database, if applicable.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
