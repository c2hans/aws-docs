---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-databasetool.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase DatabaseTool

Information about a database management tool for an Autonomous Database.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-databasetool-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-databasetool-syntax.json"></a>

```json
{
  "[ComputeCount](#cfn-odb-autonomousdatabase-databasetool-computecount)" : {{Number}},
  "[IsEnabled](#cfn-odb-autonomousdatabase-databasetool-isenabled)" : {{Boolean}},
  "[MaxIdleTimeInMinutes](#cfn-odb-autonomousdatabase-databasetool-maxidletimeinminutes)" : {{Integer}},
  "[Name](#cfn-odb-autonomousdatabase-databasetool-name)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-databasetool-syntax.yaml"></a>

```yaml
  [ComputeCount](#cfn-odb-autonomousdatabase-databasetool-computecount): {{Number}}
  [IsEnabled](#cfn-odb-autonomousdatabase-databasetool-isenabled): {{Boolean}}
  [MaxIdleTimeInMinutes](#cfn-odb-autonomousdatabase-databasetool-maxidletimeinminutes): {{Integer}}
  [Name](#cfn-odb-autonomousdatabase-databasetool-name): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-databasetool-properties"></a>

`ComputeCount`  <a name="cfn-odb-autonomousdatabase-databasetool-computecount"></a>
The compute capacity allocated to the database management tool.
*Required*: No
*Type*: Number
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`IsEnabled`  <a name="cfn-odb-autonomousdatabase-databasetool-isenabled"></a>
Indicates whether the database management tool is enabled.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MaxIdleTimeInMinutes`  <a name="cfn-odb-autonomousdatabase-databasetool-maxidletimeinminutes"></a>
The maximum amount of time, in minutes, that the database management tool can be idle before it is shut down.
*Required*: No
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Name`  <a name="cfn-odb-autonomousdatabase-databasetool-name"></a>
The name of the database management tool.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
