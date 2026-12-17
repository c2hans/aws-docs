---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-odb-autonomousdatabasebackup.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabaseBackup

Information about an Autonomous Database backup.

## Syntax
<a name="aws-resource-odb-autonomousdatabasebackup-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-odb-autonomousdatabasebackup-syntax.json"></a>

```json
{
  "Type" : "AWS::ODB::AutonomousDatabaseBackup",
  "Properties" : {
      "[AutonomousDatabaseId](#cfn-odb-autonomousdatabasebackup-autonomousdatabaseid)" : {{String}},
      "[DisplayName](#cfn-odb-autonomousdatabasebackup-displayname)" : {{String}},
      "[RetentionPeriodInDays](#cfn-odb-autonomousdatabasebackup-retentionperiodindays)" : {{Integer}},
      "[Tags](#cfn-odb-autonomousdatabasebackup-tags)" : {{[ Tag, ... ]}}
    }
}
```

### YAML
<a name="aws-resource-odb-autonomousdatabasebackup-syntax.yaml"></a>

```yaml
Type: AWS::ODB::AutonomousDatabaseBackup
Properties:
  [AutonomousDatabaseId](#cfn-odb-autonomousdatabasebackup-autonomousdatabaseid): {{String}}
  [DisplayName](#cfn-odb-autonomousdatabasebackup-displayname): {{String}}
  [RetentionPeriodInDays](#cfn-odb-autonomousdatabasebackup-retentionperiodindays): {{Integer}}
  [Tags](#cfn-odb-autonomousdatabasebackup-tags): {{
    - Tag}}
```

## Properties
<a name="aws-resource-odb-autonomousdatabasebackup-properties"></a>

`AutonomousDatabaseId`  <a name="cfn-odb-autonomousdatabasebackup-autonomousdatabaseid"></a>
The unique identifier of the Autonomous Database that the backup was created from.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-zA-Z0-9_~.-]+$`
*Minimum*: `6`
*Maximum*: `64`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`DisplayName`  <a name="cfn-odb-autonomousdatabasebackup-displayname"></a>
The user-friendly name of the Autonomous Database backup.
*Required*: No
*Type*: String
*Pattern*: `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$`
*Minimum*: `1`
*Maximum*: `255`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`RetentionPeriodInDays`  <a name="cfn-odb-autonomousdatabasebackup-retentionperiodindays"></a>
The retention period, in days, for the Autonomous Database backup.
*Required*: No
*Type*: Integer
*Minimum*: `90`
*Maximum*: `3650`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tags`  <a name="cfn-odb-autonomousdatabasebackup-tags"></a>
Property description not available.
*Required*: No
*Type*: Array of [Tag](aws-properties-odb-autonomousdatabasebackup-tag.md)
*Maximum*: `200`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

## Return values
<a name="aws-resource-odb-autonomousdatabasebackup-return-values"></a>

### Ref
<a name="aws-resource-odb-autonomousdatabasebackup-return-values-ref"></a>

### Fn::GetAtt
<a name="aws-resource-odb-autonomousdatabasebackup-return-values-fn--getatt"></a>

####
<a name="aws-resource-odb-autonomousdatabasebackup-return-values-fn--getatt-fn--getatt"></a>

`AutonomousDatabaseBackupArn`  <a name="AutonomousDatabaseBackupArn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the Autonomous Database backup.

`AutonomousDatabaseBackupId`  <a name="AutonomousDatabaseBackupId-fn::getatt"></a>
The unique identifier of the Autonomous Database backup.

`DbVersion`  <a name="DbVersion-fn::getatt"></a>
The Oracle Database software version of the Autonomous Database backup.

`IsAutomatic`  <a name="IsAutomatic-fn::getatt"></a>
Indicates whether the backup was created automatically.

`Ocid`  <a name="Ocid-fn::getatt"></a>
The Oracle Cloud Identifier (OCID) of the Autonomous Database backup.

`SizeInTBs`  <a name="SizeInTBs-fn::getatt"></a>
The size of the Autonomous Database backup, in terabytes (TB).

`Status`  <a name="Status-fn::getatt"></a>
The current status of the Autonomous Database backup.

`TimeAvailableTill`  <a name="TimeAvailableTill-fn::getatt"></a>
The date and time until which the Autonomous Database backup is available for restore.

`TimeEnded`  <a name="TimeEnded-fn::getatt"></a>
The date and time when the Autonomous Database backup ended.

`TimeStarted`  <a name="TimeStarted-fn::getatt"></a>
The date and time when the Autonomous Database backup started.

`Type`  <a name="Type-fn::getatt"></a>
The type of the Autonomous Database backup.
