---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-environmentaliasconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment EnvironmentAliasConfig

The alias routing settings for an environment.

## Syntax
<a name="aws-properties-amplifygen3-environment-environmentaliasconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-environmentaliasconfig-syntax.json"></a>

```json
{
  "[RoutingMode](#cfn-amplifygen3-environment-environmentaliasconfig-routingmode)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-environmentaliasconfig-syntax.yaml"></a>

```yaml
  [RoutingMode](#cfn-amplifygen3-environment-environmentaliasconfig-routingmode): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-environmentaliasconfig-properties"></a>

`RoutingMode`  <a name="cfn-amplifygen3-environment-environmentaliasconfig-routingmode"></a>
How the environment alias routes traffic to deployments.
*Required*: No
*Type*: String
*Allowed values*: `AUTO_ROUTE_TO_LATEST | MANUAL`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
