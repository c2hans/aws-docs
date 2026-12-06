---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-s3tables-storagelens-awsorg.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::S3Tables::StorageLens AwsOrg

<a name="aws-properties-s3tables-storagelens-awsorg-description"></a>The `AwsOrg` property type specifies Property description not available. for an [AWS::S3Tables::StorageLens](aws-resource-s3tables-storagelens.md).

## Syntax
<a name="aws-properties-s3tables-storagelens-awsorg-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-s3tables-storagelens-awsorg-syntax.json"></a>

```json
{
  "[Arn](#cfn-s3tables-storagelens-awsorg-arn)" : {{String}}
}
```

### YAML
<a name="aws-properties-s3tables-storagelens-awsorg-syntax.yaml"></a>

```yaml
  [Arn](#cfn-s3tables-storagelens-awsorg-arn): {{String}}
```

## Properties
<a name="aws-properties-s3tables-storagelens-awsorg-properties"></a>

`Arn`  <a name="cfn-s3tables-storagelens-awsorg-arn"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Pattern*: `^arn:aws[-a-z0-9]*:organizations::[0-9]{12}:organization/[a-z]-[a-z0-9]+$`
*Minimum*: `1`
*Maximum*: `2048`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
