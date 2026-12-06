---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-environmentweb.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment EnvironmentWeb

The web hosting settings for an environment.

## Syntax
<a name="aws-properties-amplifygen3-environment-environmentweb-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-environmentweb-syntax.json"></a>

```json
{
  "[AccessLogConfig](#cfn-amplifygen3-environment-environmentweb-accesslogconfig)" : {{AccessLogConfig}},
  "[EnvironmentAliasConfig](#cfn-amplifygen3-environment-environmentweb-environmentaliasconfig)" : {{EnvironmentAliasConfig}},
  "[SkewProtectionConfig](#cfn-amplifygen3-environment-environmentweb-skewprotectionconfig)" : {{SkewProtectionConfig}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-environmentweb-syntax.yaml"></a>

```yaml
  [AccessLogConfig](#cfn-amplifygen3-environment-environmentweb-accesslogconfig): {{
    AccessLogConfig}}
  [EnvironmentAliasConfig](#cfn-amplifygen3-environment-environmentweb-environmentaliasconfig): {{
    EnvironmentAliasConfig}}
  [SkewProtectionConfig](#cfn-amplifygen3-environment-environmentweb-skewprotectionconfig): {{
    SkewProtectionConfig}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-environmentweb-properties"></a>

`AccessLogConfig`  <a name="cfn-amplifygen3-environment-environmentweb-accesslogconfig"></a>
The access log delivery settings.
*Required*: No
*Type*: [AccessLogConfig](aws-properties-amplifygen3-environment-accesslogconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`EnvironmentAliasConfig`  <a name="cfn-amplifygen3-environment-environmentweb-environmentaliasconfig"></a>
The alias routing settings for the environment.
*Required*: No
*Type*: [EnvironmentAliasConfig](aws-properties-amplifygen3-environment-environmentaliasconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SkewProtectionConfig`  <a name="cfn-amplifygen3-environment-environmentweb-skewprotectionconfig"></a>
The version skew protection settings.
*Required*: No
*Type*: [SkewProtectionConfig](aws-properties-amplifygen3-environment-skewprotectionconfig.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
