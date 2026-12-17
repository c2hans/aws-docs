---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase CrossRegionDisasterRecoveryConfiguration

The configuration for creating an Autonomous Database as a cross-Region disaster recovery peer.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-syntax.json"></a>

```json
{
  "[IsReplicateAutomaticBackups](#cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-isreplicateautomaticbackups)" : {{Boolean}},
  "[RemoteDisasterRecoveryType](#cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-remotedisasterrecoverytype)" : {{String}},
  "[SourceAutonomousDatabaseArn](#cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-sourceautonomousdatabasearn)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-syntax.yaml"></a>

```yaml
  [IsReplicateAutomaticBackups](#cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-isreplicateautomaticbackups): {{Boolean}}
  [RemoteDisasterRecoveryType](#cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-remotedisasterrecoverytype): {{String}}
  [SourceAutonomousDatabaseArn](#cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-sourceautonomousdatabasearn): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-properties"></a>

`IsReplicateAutomaticBackups`  <a name="cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-isreplicateautomaticbackups"></a>
Indicates whether automatic backups are replicated to the disaster recovery database.
*Required*: No
*Type*: Boolean
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`RemoteDisasterRecoveryType`  <a name="cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-remotedisasterrecoverytype"></a>
The type of remote disaster recovery to configure, either Autonomous Data Guard or backup-based.
*Required*: Yes
*Type*: String
*Allowed values*: `ADG | BACKUP_BASED`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`SourceAutonomousDatabaseArn`  <a name="cfn-odb-autonomousdatabase-crossregiondisasterrecoveryconfiguration-sourceautonomousdatabasearn"></a>
The Amazon Resource Name (ARN) of the source Autonomous Database for the cross-Region disaster recovery configuration.
*Required*: Yes
*Type*: String
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
