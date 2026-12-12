---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-dsql-stream.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::DSQL::Stream

The `AWS::DSQL::Stream` resource specifies a change data capture (CDC) stream for an Amazon Aurora DSQL cluster. The stream delivers changes to an Amazon Kinesis data stream. For each committed transaction, it delivers one JSON record for each row that has a net change from an `INSERT`, `UPDATE`, or `DELETE`. Aurora DSQL delivers each record at least once, so consumers might receive duplicate records. For more information, see [Change data capture streams](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/cdc-streams.html) in the *Amazon Aurora DSQL User Guide*.

Aurora DSQL doesn't support updating a stream's cluster, target, ordering, or format. If you change any property other than `Tags`, CloudFormation replaces the stream: it creates the new stream before it deletes the old one. Each cluster can have up to five streams, and you can't increase this quota. Before you update a property that requires replacement, make sure that the cluster for the new stream has fewer than five streams.

**Note**
For a multi-Region cluster, create the stream after you peer the cluster with a cluster in another AWS Region and it reaches `ACTIVE`. While the cluster is in `PENDING_SETUP`, `CreateStream` returns a validation error.

## Syntax
<a name="aws-resource-dsql-stream-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-resource-dsql-stream-syntax.json"></a>

```json
{
  "Type" : "AWS::DSQL::Stream",
  "Properties" : {
      "[ClusterIdentifier](#cfn-dsql-stream-clusteridentifier)" : {{String}},
      "[Format](#cfn-dsql-stream-format)" : {{String}},
      "[Ordering](#cfn-dsql-stream-ordering)" : {{String}},
      "[Tags](#cfn-dsql-stream-tags)" : {{[ Tag, ... ]}},
      "[TargetDefinition](#cfn-dsql-stream-targetdefinition)" : {{TargetDefinition}}
    }
}
```

### YAML
<a name="aws-resource-dsql-stream-syntax.yaml"></a>

```yaml
Type: AWS::DSQL::Stream
Properties:
  [ClusterIdentifier](#cfn-dsql-stream-clusteridentifier): {{String}}
  [Format](#cfn-dsql-stream-format): {{String}}
  [Ordering](#cfn-dsql-stream-ordering): {{String}}
  [Tags](#cfn-dsql-stream-tags): {{
    - Tag}}
  [TargetDefinition](#cfn-dsql-stream-targetdefinition): {{
    TargetDefinition}}
```

## Properties
<a name="aws-resource-dsql-stream-properties"></a>

`ClusterIdentifier`  <a name="cfn-dsql-stream-clusteridentifier"></a>
The ID of the cluster to stream changes from. To reference a cluster in the same template, use `Ref` on the `AWS::DSQL::Cluster` resource. On a multi-Region cluster, a stream in any one Region captures the changes committed in every Region of the cluster.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-z0-9]{26}$`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Format`  <a name="cfn-dsql-stream-format"></a>
The format of the stream records. The only supported value is `JSON`.
*Required*: Yes
*Type*: String
*Allowed values*: `JSON`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Ordering`  <a name="cfn-dsql-stream-ordering"></a>
The ordering mode for the stream. The only supported value is `UNORDERED`: records can arrive out of commit order.
*Required*: Yes
*Type*: String
*Allowed values*: `UNORDERED`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`Tags`  <a name="cfn-dsql-stream-tags"></a>
An array of key-value pairs to apply to the stream. You can update tags without replacing the stream. Each stream can have up to 50 tags.
*Required*: No
*Type*: Array of [Tag](aws-properties-dsql-stream-tag.md)
*Maximum*: `50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TargetDefinition`  <a name="cfn-dsql-stream-targetdefinition"></a>
The destination that the stream delivers change records to. The only supported destination is a Kinesis data stream.
*Required*: Yes
*Type*: [TargetDefinition](aws-properties-dsql-stream-targetdefinition.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

## Return values
<a name="aws-resource-dsql-stream-return-values"></a>

### Ref
<a name="aws-resource-dsql-stream-return-values-ref"></a>

When you pass the logical ID of this resource to the intrinsic `Ref` function, `Ref` returns the Amazon Resource Name (ARN) of the stream. To get the stream ID, use `Fn::GetAtt` with `StreamIdentifier`.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

### Fn::GetAtt
<a name="aws-resource-dsql-stream-return-values-fn--getatt"></a>

The `Fn::GetAtt` intrinsic function returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using the `Fn::GetAtt` intrinsic function, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html).

The following attributes are available for the `AWS::DSQL::Stream` resource:

####
<a name="aws-resource-dsql-stream-return-values-fn--getatt-fn--getatt"></a>

`Arn`  <a name="Arn-fn::getatt"></a>
The Amazon Resource Name (ARN) of the stream.

`CreationTime`  <a name="CreationTime-fn::getatt"></a>
The time when the stream was created, as an ISO 8601 timestamp in UTC (for example, `2026-12-04T21:16:01.372Z`).

`Status`  <a name="Status-fn::getatt"></a>
The status of the stream when CloudFormation last created or updated it. For the current status and what each status means, see [Monitoring streams](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/cdc-monitoring.html) in the *Amazon Aurora DSQL User Guide*.

`StreamIdentifier`  <a name="StreamIdentifier-fn::getatt"></a>
The ID of the stream.

## See also
<a name="aws-resource-dsql-stream--seealso"></a>

For more information about change data capture, see [Change data capture streams](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/cdc-streams.html) in the *Amazon Aurora DSQL User Guide*.

For the IAM role that a stream uses, see [Configuring IAM](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/cdc-iam.html) in the *Amazon Aurora DSQL User Guide*.

For stream statuses and troubleshooting, see [Monitoring streams](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/cdc-monitoring.html) in the *Amazon Aurora DSQL User Guide*.
