---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-dsql-cluster-pointintimesource.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DSQL::Cluster PointInTimeSource

Specifies a source cluster and the point in its history to create a cluster from.

## Syntax
<a name="aws-properties-dsql-cluster-pointintimesource-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-dsql-cluster-pointintimesource-syntax.json"></a>

```json
{
  "[SourceClusterIdentifier](#cfn-dsql-cluster-pointintimesource-sourceclusteridentifier)" : {{String}},
  "[Target](#cfn-dsql-cluster-pointintimesource-target)" : {{PointInTimeTarget}}
}
```

### YAML
<a name="aws-properties-dsql-cluster-pointintimesource-syntax.yaml"></a>

```yaml
  [SourceClusterIdentifier](#cfn-dsql-cluster-pointintimesource-sourceclusteridentifier): {{String}}
  [Target](#cfn-dsql-cluster-pointintimesource-target): {{
    PointInTimeTarget}}
```

## Properties
<a name="aws-properties-dsql-cluster-pointintimesource-properties"></a>

`SourceClusterIdentifier`  <a name="cfn-dsql-cluster-pointintimesource-sourceclusteridentifier"></a>
The ID or ARN of the source cluster. The source cluster must be in the same partition, Region, and account as the new cluster. A cluster in `DELETED` status can be a source until its recovery period ends.
*Required*: Yes
*Type*: String
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Target`  <a name="cfn-dsql-cluster-pointintimesource-target"></a>
The point in the source cluster's history to create the cluster from. The point must be within the source cluster's recovery period.
The source cluster's recovery period moves forward with time, so a fixed point eventually falls outside it. After that, the template can't create the cluster again, for example in a new stack. An existing stack isn't affected, because CloudFormation uses `Source` only when it creates the cluster.
*Required*: Yes
*Type*: [PointInTimeTarget](aws-properties-dsql-cluster-pointintimetarget.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
