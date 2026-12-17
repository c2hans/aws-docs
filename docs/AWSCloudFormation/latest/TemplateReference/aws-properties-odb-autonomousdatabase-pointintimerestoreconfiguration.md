---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase PointInTimeRestoreConfiguration

The configuration for creating an Autonomous Database by restoring to a point in time.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration-syntax.json"></a>

```json
{
  "[CloneTableSpaceList](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-clonetablespacelist)" : {{[ Integer, ... ]}},
  "[CloneType](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-clonetype)" : {{String}},
  "[SourceAutonomousDatabaseId](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-sourceautonomousdatabaseid)" : {{String}},
  "[Timestamp](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-timestamp)" : {{String}},
  "[UseLatestAvailableBackupTimestamp](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-uselatestavailablebackuptimestamp)" : {{Boolean}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration-syntax.yaml"></a>

```yaml
  [CloneTableSpaceList](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-clonetablespacelist): {{
    - Integer}}
  [CloneType](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-clonetype): {{String}}
  [SourceAutonomousDatabaseId](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-sourceautonomousdatabaseid): {{String}}
  [Timestamp](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-timestamp): {{String}}
  [UseLatestAvailableBackupTimestamp](#cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-uselatestavailablebackuptimestamp): {{Boolean}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-pointintimerestoreconfiguration-properties"></a>

`CloneTableSpaceList`  <a name="cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-clonetablespacelist"></a>
The list of tablespace identifiers to clone from the point-in-time restore.
*Required*: No
*Type*: Array of Integer
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`CloneType`  <a name="cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-clonetype"></a>
The type of clone to create from the point-in-time restore.
*Required*: Yes
*Type*: String
*Allowed values*: `FULL | METADATA | PARTIAL`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`SourceAutonomousDatabaseId`  <a name="cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-sourceautonomousdatabaseid"></a>
The unique identifier of the source Autonomous Database to restore from.
*Required*: Yes
*Type*: String
*Pattern*: `^(arn:(?:aws|aws-cn|aws-us-gov|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}|[a-zA-Z0-9_~.-]{6,64})$`
*Minimum*: `6`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Timestamp`  <a name="cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-timestamp"></a>
The date and time to which to restore the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`UseLatestAvailableBackupTimestamp`  <a name="cfn-odb-autonomousdatabase-pointintimerestoreconfiguration-uselatestavailablebackuptimestamp"></a>
Indicates whether to use the latest available backup timestamp for the restore.
*Required*: No
*Type*: Boolean
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
