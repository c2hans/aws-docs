---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-amplifygen3-integrationconfiguration-s3configuration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::AmplifyGen3::IntegrationConfiguration S3Configuration

The configuration for an Amazon S3 integration resource.

## Syntax
<a name="aws-properties-amplifygen3-integrationconfiguration-s3configuration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-amplifygen3-integrationconfiguration-s3configuration-syntax.json"></a>

```json
{
  "[BucketArn](#cfn-amplifygen3-integrationconfiguration-s3configuration-bucketarn)" : {{String}}
}
```

### YAML
<a name="aws-properties-amplifygen3-integrationconfiguration-s3configuration-syntax.yaml"></a>

```yaml
  [BucketArn](#cfn-amplifygen3-integrationconfiguration-s3configuration-bucketarn): {{String}}
```

## Properties
<a name="aws-properties-amplifygen3-integrationconfiguration-s3configuration-properties"></a>

`BucketArn`  <a name="cfn-amplifygen3-integrationconfiguration-s3configuration-bucketarn"></a>
The Amazon Resource Name (ARN) of the Amazon S3 bucket.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
