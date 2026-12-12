---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-dsql-cluster-source.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DSQL::Cluster Source

Specifies the data that a cluster is created from.

## Syntax
<a name="aws-properties-dsql-cluster-source-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-dsql-cluster-source-syntax.json"></a>

```json
{
  "[PointInTime](#cfn-dsql-cluster-source-pointintime)" : {{PointInTimeSource}}
}
```

### YAML
<a name="aws-properties-dsql-cluster-source-syntax.yaml"></a>

```yaml
  [PointInTime](#cfn-dsql-cluster-source-pointintime): {{
    PointInTimeSource}}
```

## Properties
<a name="aws-properties-dsql-cluster-source-properties"></a>

`PointInTime`  <a name="cfn-dsql-cluster-source-pointintime"></a>
Creates the cluster from a source cluster's data at a point in time.
*Required*: Yes
*Type*: [PointInTimeSource](aws-properties-dsql-cluster-pointintimesource.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
