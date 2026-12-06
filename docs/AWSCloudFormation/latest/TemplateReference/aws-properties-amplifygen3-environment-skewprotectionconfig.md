---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-environment-skewprotectionconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::Environment SkewProtectionConfig

The version skew protection settings for an environment.

## Syntax
<a name="aws-properties-amplifygen3-environment-skewprotectionconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-environment-skewprotectionconfig-syntax.json"></a>

```json
{
  "[CookieMaxAgeSeconds](#cfn-amplifygen3-environment-skewprotectionconfig-cookiemaxageseconds)" : {{Integer}},
  "[Status](#cfn-amplifygen3-environment-skewprotectionconfig-status)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-environment-skewprotectionconfig-syntax.yaml"></a>

```yaml
  [CookieMaxAgeSeconds](#cfn-amplifygen3-environment-skewprotectionconfig-cookiemaxageseconds): {{Integer}}
  [Status](#cfn-amplifygen3-environment-skewprotectionconfig-status): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-environment-skewprotectionconfig-properties"></a>

`CookieMaxAgeSeconds`  <a name="cfn-amplifygen3-environment-skewprotectionconfig-cookiemaxageseconds"></a>
The maximum age, in seconds, of the version skew protection cookie.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `604800`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Status`  <a name="cfn-amplifygen3-environment-skewprotectionconfig-status"></a>
Specifies whether version skew protection is enabled for the environment.
*Required*: No
*Type*: String
*Allowed values*: `ENABLED | DISABLED`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
