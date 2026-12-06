---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-environmentsourceconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment EnvironmentSourceConfig

The source configuration for an environment.

## Syntax
<a name="aws-properties-amplifygen3-environment-environmentsourceconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-environmentsourceconfig-syntax.json"></a>

```json
{
  "[GitSource](#cfn-amplifygen3-environment-environmentsourceconfig-gitsource)" : {{GitSource}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-environmentsourceconfig-syntax.yaml"></a>

```yaml
  [GitSource](#cfn-amplifygen3-environment-environmentsourceconfig-gitsource): {{
    GitSource}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-environmentsourceconfig-properties"></a>

`GitSource`  <a name="cfn-amplifygen3-environment-environmentsourceconfig-gitsource"></a>
The Git source information.
*Required*: Yes
*Type*: [GitSource](aws-properties-amplifygen3-environment-gitsource.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
