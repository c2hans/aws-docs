---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-autonomousdatabaseapex.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase AutonomousDatabaseApex

The Oracle Application Express (APEX) details for an Autonomous Database.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseapex-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseapex-syntax.json"></a>

```json
{
  "[ApexVersion](#cfn-odb-autonomousdatabase-autonomousdatabaseapex-apexversion)" : {{String}},
  "[OrdsVersion](#cfn-odb-autonomousdatabase-autonomousdatabaseapex-ordsversion)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseapex-syntax.yaml"></a>

```yaml
  [ApexVersion](#cfn-odb-autonomousdatabase-autonomousdatabaseapex-apexversion): {{String}}
  [OrdsVersion](#cfn-odb-autonomousdatabase-autonomousdatabaseapex-ordsversion): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-autonomousdatabaseapex-properties"></a>

`ApexVersion`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseapex-apexversion"></a>
The Oracle Application Express (APEX) version of the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`OrdsVersion`  <a name="cfn-odb-autonomousdatabase-autonomousdatabaseapex-ordsversion"></a>
The Oracle REST Data Services (ORDS) version of the Autonomous Database.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
