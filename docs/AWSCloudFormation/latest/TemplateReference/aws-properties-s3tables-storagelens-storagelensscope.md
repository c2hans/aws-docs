---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-s3tables-storagelens-storagelensscope.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::S3Tables::StorageLens StorageLensScope

The table buckets and Regions that an S3 Storage Lens configuration includes or excludes.

## Syntax
<a name="aws-properties-s3tables-storagelens-storagelensscope-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-s3tables-storagelens-storagelensscope-syntax.json"></a>

```json
{
  "[Regions](#cfn-s3tables-storagelens-storagelensscope-regions)" : {{[ String, ... ]}},
  "[TableBuckets](#cfn-s3tables-storagelens-storagelensscope-tablebuckets)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-s3tables-storagelens-storagelensscope-syntax.yaml"></a>

```yaml
  [Regions](#cfn-s3tables-storagelens-storagelensscope-regions): {{
    - String}}
  [TableBuckets](#cfn-s3tables-storagelens-storagelensscope-tablebuckets): {{
    - String}}
```

## Properties
<a name="aws-properties-s3tables-storagelens-storagelensscope-properties"></a>

`Regions`  <a name="cfn-s3tables-storagelens-storagelensscope-regions"></a>
The Regions, such as `us-east-1`, up to 50. A configuration can report on table buckets in Regions other than its home Region.
*Required*: No
*Type*: Array of String
*Minimum*: `5`
*Maximum*: `30`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TableBuckets`  <a name="cfn-s3tables-storagelens-storagelensscope-tablebuckets"></a>
The Amazon Resource Names (ARNs) of the table buckets, up to 50.
*Required*: No
*Type*: Array of String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
