---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::IntegrationConfiguration ResourceConfiguration

The resource configuration for an integration.

## Syntax
<a name="aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration-syntax.json"></a>

```json
{
  "[Bedrock](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-bedrock)" : {{BedrockConfiguration}},
  "[Custom](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-custom)" : {{CustomConfiguration}},
  "[Dsql](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-dsql)" : {{DsqlConfiguration}},
  "[S3](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-s3)" : {{S3Configuration}}
}
```

### YAML
<a name="aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration-syntax.yaml"></a>

```yaml
  [Bedrock](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-bedrock): {{
    BedrockConfiguration}}
  [Custom](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-custom): {{
    CustomConfiguration}}
  [Dsql](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-dsql): {{
    DsqlConfiguration}}
  [S3](#cfn-amplifygen3-integrationconfiguration-resourceconfiguration-s3): {{
    S3Configuration}}
```

## Properties
<a name="aws-properties-amplifygen3-integrationconfiguration-resourceconfiguration-properties"></a>

`Bedrock`  <a name="cfn-amplifygen3-integrationconfiguration-resourceconfiguration-bedrock"></a>
The Amazon Bedrock integration resource configuration.
*Required*: No
*Type*: [BedrockConfiguration](aws-properties-amplifygen3-integrationconfiguration-bedrockconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Custom`  <a name="cfn-amplifygen3-integrationconfiguration-resourceconfiguration-custom"></a>
The custom integration resource configuration.
*Required*: No
*Type*: [CustomConfiguration](aws-properties-amplifygen3-integrationconfiguration-customconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Dsql`  <a name="cfn-amplifygen3-integrationconfiguration-resourceconfiguration-dsql"></a>
The Amazon Aurora DSQL integration resource configuration.
*Required*: No
*Type*: [DsqlConfiguration](aws-properties-amplifygen3-integrationconfiguration-dsqlconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`S3`  <a name="cfn-amplifygen3-integrationconfiguration-resourceconfiguration-s3"></a>
The Amazon S3 integration resource configuration.
*Required*: No
*Type*: [S3Configuration](aws-properties-amplifygen3-integrationconfiguration-s3configuration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
