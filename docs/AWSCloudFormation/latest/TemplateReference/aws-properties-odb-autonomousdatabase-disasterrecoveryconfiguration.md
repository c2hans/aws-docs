---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-disasterrecoveryconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase DisasterRecoveryConfiguration

The disaster recovery configuration for an Autonomous Database.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-disasterrecoveryconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-disasterrecoveryconfiguration-syntax.json"></a>

```json
{
  "[DisasterRecoveryType](#cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-disasterrecoverytype)" : {{String}},
  "[IsReplicateAutomaticBackups](#cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-isreplicateautomaticbackups)" : {{Boolean}},
  "[IsSnapshotStandby](#cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-issnapshotstandby)" : {{Boolean}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-disasterrecoveryconfiguration-syntax.yaml"></a>

```yaml
  [DisasterRecoveryType](#cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-disasterrecoverytype): {{String}}
  [IsReplicateAutomaticBackups](#cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-isreplicateautomaticbackups): {{Boolean}}
  [IsSnapshotStandby](#cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-issnapshotstandby): {{Boolean}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-disasterrecoveryconfiguration-properties"></a>

`DisasterRecoveryType`  <a name="cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-disasterrecoverytype"></a>
The type of disaster recovery configured for the Autonomous Database.
*Required*: No
*Type*: String
*Allowed values*: `ADG | BACKUP_BASED`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsReplicateAutomaticBackups`  <a name="cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-isreplicateautomaticbackups"></a>
Indicates whether automatic backups are replicated to the disaster recovery database.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsSnapshotStandby`  <a name="cfn-odb-autonomousdatabase-disasterrecoveryconfiguration-issnapshotstandby"></a>
Indicates whether the standby database is a snapshot standby.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
