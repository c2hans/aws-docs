---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-integrationconfiguration-bedrockconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::IntegrationConfiguration BedrockConfiguration

The configuration for an Amazon Bedrock integration resource.

## Syntax
<a name="aws-properties-amplifygen3-integrationconfiguration-bedrockconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-integrationconfiguration-bedrockconfiguration-syntax.json"></a>

```json
{
  "[ModelId](#cfn-amplifygen3-integrationconfiguration-bedrockconfiguration-modelid)" : {{String}},
  "[RegionName](#cfn-amplifygen3-integrationconfiguration-bedrockconfiguration-regionname)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-integrationconfiguration-bedrockconfiguration-syntax.yaml"></a>

```yaml
  [ModelId](#cfn-amplifygen3-integrationconfiguration-bedrockconfiguration-modelid): {{String}}
  [RegionName](#cfn-amplifygen3-integrationconfiguration-bedrockconfiguration-regionname): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-integrationconfiguration-bedrockconfiguration-properties"></a>

`ModelId`  <a name="cfn-amplifygen3-integrationconfiguration-bedrockconfiguration-modelid"></a>
The ID of the Amazon Bedrock model.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RegionName`  <a name="cfn-amplifygen3-integrationconfiguration-bedrockconfiguration-regionname"></a>
The AWS Region of the resource.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-z]{2}(-[a-z]+)+-\d$`
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
