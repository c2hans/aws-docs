---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-dsql-cluster-pointintimetarget.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DSQL::Cluster PointInTimeTarget

Specifies a point in a source cluster's history. Specify exactly one of `Timestamp` or `Timespec`.

## Syntax
<a name="aws-properties-dsql-cluster-pointintimetarget-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-dsql-cluster-pointintimetarget-syntax.json"></a>

```json
{
  "[Timespec](#cfn-dsql-cluster-pointintimetarget-timespec)" : {{Timespec}},
  "[Timestamp](#cfn-dsql-cluster-pointintimetarget-timestamp)" : {{String}}
}
```

### YAML
<a name="aws-properties-dsql-cluster-pointintimetarget-syntax.yaml"></a>

```yaml
  [Timespec](#cfn-dsql-cluster-pointintimetarget-timespec): {{
    Timespec}}
  [Timestamp](#cfn-dsql-cluster-pointintimetarget-timestamp): {{String}}
```

## Properties
<a name="aws-properties-dsql-cluster-pointintimetarget-properties"></a>

`Timespec`  <a name="cfn-dsql-cluster-pointintimetarget-timespec"></a>
The point in time as seconds and nanoseconds since 1970-01-01T00:00:00Z.
*Required*: No
*Type*: [Timespec](aws-properties-dsql-cluster-timespec.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Timestamp`  <a name="cfn-dsql-cluster-pointintimetarget-timestamp"></a>
The point in time in RFC 3339 format, for example `2026-06-13T18:30:00Z`. Aurora DSQL keeps fractional seconds to the millisecond.
*Required*: No
*Type*: String
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
