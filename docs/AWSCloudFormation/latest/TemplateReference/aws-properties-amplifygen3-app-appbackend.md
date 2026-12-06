---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-app-appbackend.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::App AppBackend

The backend settings for an app, with defaults applied.

## Syntax
<a name="aws-properties-amplifygen3-app-appbackend-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-app-appbackend-syntax.json"></a>

```json
{
  "[MigrationsDirectory](#cfn-amplifygen3-app-appbackend-migrationsdirectory)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-app-appbackend-syntax.yaml"></a>

```yaml
  [MigrationsDirectory](#cfn-amplifygen3-app-appbackend-migrationsdirectory): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-app-appbackend-properties"></a>

`MigrationsDirectory`  <a name="cfn-amplifygen3-app-appbackend-migrationsdirectory"></a>
The directory that contains the migration files, relative to the root of the source.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
