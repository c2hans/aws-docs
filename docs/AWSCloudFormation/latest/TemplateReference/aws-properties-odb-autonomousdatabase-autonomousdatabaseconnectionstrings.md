---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase AutonomousDatabaseConnectionStrings

The connection strings used to connect to an Autonomous Database.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-syntax.json"></a>

```json
{
  "[Dedicated](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-dedicated)" : {{String}},
  "[High](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-high)" : {{String}},
  "[Low](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-low)" : {{String}},
  "[Medium](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-medium)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-syntax.yaml"></a>

```yaml
  [Dedicated](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-dedicated): {{String}}
  [High](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-high): {{String}}
  [Low](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-low): {{String}}
  [Medium](#cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-medium): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-properties"></a>

`Dedicated`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-dedicated"></a>
The connection string for connecting to the Autonomous Database with a dedicated service.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`High`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-high"></a>
The connection string for the high-priority database service.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Low`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-low"></a>
The connection string for the low-priority database service.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Medium`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseconnectionstrings-medium"></a>
The connection string for the medium-priority database service.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
