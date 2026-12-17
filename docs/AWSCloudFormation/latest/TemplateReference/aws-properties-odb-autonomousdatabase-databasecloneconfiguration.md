---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-databasecloneconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase DatabaseCloneConfiguration

The configuration for creating an Autonomous Database as a clone of an existing database.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-databasecloneconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-databasecloneconfiguration-syntax.json"></a>

```json
{
  "[CloneType](#cfn-odb-autonomousdatabase-databasecloneconfiguration-clonetype)" : {{String}},
  "[SourceAutonomousDatabaseId](#cfn-odb-autonomousdatabase-databasecloneconfiguration-sourceautonomousdatabaseid)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-databasecloneconfiguration-syntax.yaml"></a>

```yaml
  [CloneType](#cfn-odb-autonomousdatabase-databasecloneconfiguration-clonetype): {{String}}
  [SourceAutonomousDatabaseId](#cfn-odb-autonomousdatabase-databasecloneconfiguration-sourceautonomousdatabaseid): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-databasecloneconfiguration-properties"></a>

`CloneType`  <a name="cfn-odb-autonomousdatabase-databasecloneconfiguration-clonetype"></a>
The type of clone to create, either a full clone, a metadata clone, or a partial clone.
*Required*: Yes
*Type*: String
*Allowed values*: `FULL | METADATA | PARTIAL`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`SourceAutonomousDatabaseId`  <a name="cfn-odb-autonomousdatabase-databasecloneconfiguration-sourceautonomousdatabaseid"></a>
The unique identifier of the source Autonomous Database to clone.
*Required*: Yes
*Type*: String
*Pattern*: `^(arn:(?:aws|aws-cn|aws-us-gov|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}|[a-zA-Z0-9_~.-]{6,64})$`
*Minimum*: `6`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
