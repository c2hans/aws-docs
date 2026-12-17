---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-sourceconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase SourceConfiguration

The configuration details for the source used to create an Autonomous Database. This is a union, so only one of the following members can be specified.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-sourceconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-sourceconfiguration-syntax.json"></a>

```json
{
  "[CloneToRefreshable](#cfn-odb-autonomousdatabase-sourceconfiguration-clonetorefreshable)" : {{CloneToRefreshableConfiguration}},
  "[CrossRegionDataGuard](#cfn-odb-autonomousdatabase-sourceconfiguration-crossregiondataguard)" : {{CrossRegionDataGuardConfiguration}},
  "[CrossRegionDisasterRecovery](#cfn-odb-autonomousdatabase-sourceconfiguration-crossregiondisasterrecovery)" : {{CrossRegionDisasterRecoveryConfiguration}},
  "[DatabaseClone](#cfn-odb-autonomousdatabase-sourceconfiguration-databaseclone)" : {{DatabaseCloneConfiguration}},
  "[PointInTimeRestore](#cfn-odb-autonomousdatabase-sourceconfiguration-pointintimerestore)" : {{PointInTimeRestoreConfiguration}},
  "[RestoreFromBackup](#cfn-odb-autonomousdatabase-sourceconfiguration-restorefrombackup)" : {{RestoreFromBackupConfiguration}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-sourceconfiguration-syntax.yaml"></a>

```yaml
  [CloneToRefreshable](#cfn-odb-autonomousdatabase-sourceconfiguration-clonetorefreshable): {{
    CloneToRefreshableConfiguration}}
  [CrossRegionDataGuard](#cfn-odb-autonomousdatabase-sourceconfiguration-crossregiondataguard): {{
    CrossRegionDataGuardConfiguration}}
  [CrossRegionDisasterRecovery](#cfn-odb-autonomousdatabase-sourceconfiguration-crossregiondisasterrecovery): {{
    CrossRegionDisasterRecoveryConfiguration}}
  [DatabaseClone](#cfn-odb-autonomousdatabase-sourceconfiguration-databaseclone): {{
    DatabaseCloneConfiguration}}
  [PointInTimeRestore](#cfn-odb-autonomousdatabase-sourceconfiguration-pointintimerestore): {{
    PointInTimeRestoreConfiguration}}
  [RestoreFromBackup](#cfn-odb-autonomousdatabase-sourceconfiguration-restorefrombackup): {{
    RestoreFromBackupConfiguration}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-sourceconfiguration-properties"></a>

`CloneToRefreshable`  <a name="cfn-odb-autonomousdatabase-sourceconfiguration-clonetorefreshable"></a>
The configuration for creating the Autonomous Database as a refreshable clone.
*Required*: No
*Type*: [CloneToRefreshableConfiguration](aws-properties-odb-autonomousdatabase-clonetorefreshableconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`CrossRegionDataGuard`  <a name="cfn-odb-autonomousdatabase-sourceconfiguration-crossregiondataguard"></a>
The configuration for creating the Autonomous Database as a cross-Region Oracle Data Guard peer.
*Required*: No
*Type*: [CrossRegionDataGuardConfiguration](aws-properties-odb-autonomousdatabase-crossregiondataguardconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`CrossRegionDisasterRecovery`  <a name="cfn-odb-autonomousdatabase-sourceconfiguration-crossregiondisasterrecovery"></a>
The configuration for creating the Autonomous Database as a cross-Region disaster recovery peer.
*Required*: No
*Type*: [CrossRegionDisasterRecoveryConfiguration](aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`DatabaseClone`  <a name="cfn-odb-autonomousdatabase-sourceconfiguration-databaseclone"></a>
The configuration for creating the Autonomous Database as a clone of an existing database.
*Required*: No
*Type*: [DatabaseCloneConfiguration](aws-properties-odb-autonomousdatabase-databasecloneconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`PointInTimeRestore`  <a name="cfn-odb-autonomousdatabase-sourceconfiguration-pointintimerestore"></a>
The configuration for creating the Autonomous Database by restoring to a point in time.
*Required*: No
*Type*: [PointInTimeRestoreConfiguration](aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`RestoreFromBackup`  <a name="cfn-odb-autonomousdatabase-sourceconfiguration-restorefrombackup"></a>
The configuration for creating the Autonomous Database by restoring from a backup.
*Required*: No
*Type*: [RestoreFromBackupConfiguration](aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
