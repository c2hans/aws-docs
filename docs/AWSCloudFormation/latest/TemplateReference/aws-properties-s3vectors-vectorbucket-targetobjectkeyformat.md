---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-s3vectors-vectorbucket-targetobjectkeyformat.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::S3Vectors::VectorBucket TargetObjectKeyFormat

The key format of the log objects. Only `PartitionedPrefix` is supported.

## Syntax
<a name="aws-properties-s3vectors-vectorbucket-targetobjectkeyformat-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-s3vectors-vectorbucket-targetobjectkeyformat-syntax.json"></a>

```json
{
  "[PartitionedPrefix](#cfn-s3vectors-vectorbucket-targetobjectkeyformat-partitionedprefix)" : {{PartitionedPrefix}}
}
```

### YAML
<a name="aws-properties-s3vectors-vectorbucket-targetobjectkeyformat-syntax.yaml"></a>

```yaml
  [PartitionedPrefix](#cfn-s3vectors-vectorbucket-targetobjectkeyformat-partitionedprefix): {{
    PartitionedPrefix}}
```

## Properties
<a name="aws-properties-s3vectors-vectorbucket-targetobjectkeyformat-properties"></a>

`PartitionedPrefix`  <a name="cfn-s3vectors-vectorbucket-targetobjectkeyformat-partitionedprefix"></a>
Partitions log object keys by date.
*Required*: Yes
*Type*: [PartitionedPrefix](aws-properties-s3vectors-vectorbucket-partitionedprefix.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
