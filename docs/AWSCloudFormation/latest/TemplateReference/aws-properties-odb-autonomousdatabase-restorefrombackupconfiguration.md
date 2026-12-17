---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase RestoreFromBackupConfiguration

The configuration for creating an Autonomous Database by restoring from a backup.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration-syntax.json"></a>

```json
{
  "[AutonomousDatabaseBackupId](#cfn-odb-autonomousdatabase-restorefrombackupconfiguration-autonomousdatabasebackupid)" : {{String}},
  "[CloneTableSpaceList](#cfn-odb-autonomousdatabase-restorefrombackupconfiguration-clonetablespacelist)" : {{[ Integer, ... ]}},
  "[CloneType](#cfn-odb-autonomousdatabase-restorefrombackupconfiguration-clonetype)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration-syntax.yaml"></a>

```yaml
  [AutonomousDatabaseBackupId](#cfn-odb-autonomousdatabase-restorefrombackupconfiguration-autonomousdatabasebackupid): {{String}}
  [CloneTableSpaceList](#cfn-odb-autonomousdatabase-restorefrombackupconfiguration-clonetablespacelist): {{
    - Integer}}
  [CloneType](#cfn-odb-autonomousdatabase-restorefrombackupconfiguration-clonetype): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-restorefrombackupconfiguration-properties"></a>

`AutonomousDatabaseBackupId`  <a name="cfn-odb-autonomousdatabase-restorefrombackupconfiguration-autonomousdatabasebackupid"></a>
The unique identifier of the Autonomous Database backup to restore from.
*Required*: Yes
*Type*: String
*Pattern*: `^(arn:(?:aws|aws-cn|aws-us-gov|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}|[a-zA-Z0-9_~.-]{6,64})$`
*Minimum*: `6`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`CloneTableSpaceList`  <a name="cfn-odb-autonomousdatabase-restorefrombackupconfiguration-clonetablespacelist"></a>
The list of tablespace identifiers to clone from the backup.
*Required*: No
*Type*: Array of Integer
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`CloneType`  <a name="cfn-odb-autonomousdatabase-restorefrombackupconfiguration-clonetype"></a>
The type of clone to create from the backup.
*Required*: Yes
*Type*: String
*Allowed values*: `FULL | METADATA | PARTIAL`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
