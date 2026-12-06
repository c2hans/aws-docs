---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-integrationconfiguration-customconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::IntegrationConfiguration CustomConfiguration

The configuration for a custom integration resource that you bring to the integration.

## Syntax
<a name="aws-properties-amplifygen3-integrationconfiguration-customconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-integrationconfiguration-customconfiguration-syntax.json"></a>

```json
{
  "[ResourceArn](#cfn-amplifygen3-integrationconfiguration-customconfiguration-resourcearn)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-integrationconfiguration-customconfiguration-syntax.yaml"></a>

```yaml
  [ResourceArn](#cfn-amplifygen3-integrationconfiguration-customconfiguration-resourcearn): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-integrationconfiguration-customconfiguration-properties"></a>

`ResourceArn`  <a name="cfn-amplifygen3-integrationconfiguration-customconfiguration-resourcearn"></a>
The Amazon Resource Name (ARN) of the resource.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
