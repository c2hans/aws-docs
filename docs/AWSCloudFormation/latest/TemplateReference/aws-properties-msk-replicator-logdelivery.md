---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-msk-replicator-logdelivery.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MSK::Replicator LogDelivery

Configuration for log delivery to customer destinations.

If you omit `LogDelivery` when you update the replicator, the replicator keeps its current log delivery settings. The same behavior applies during a rollback.

**Note**
`LogDelivery` cannot be updated in the same request as `TopicReplication` or `ConsumerGroupReplication`. Update either `LogDelivery` or `TopicReplication` and `ConsumerGroupReplication` in separate requests.

## Syntax
<a name="aws-properties-msk-replicator-logdelivery-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-msk-replicator-logdelivery-syntax.json"></a>

```json
{
  "[ReplicatorLogDelivery](#cfn-msk-replicator-logdelivery-replicatorlogdelivery)" : {{ReplicatorLogDelivery}}
}
```

### YAML
<a name="aws-properties-msk-replicator-logdelivery-syntax.yaml"></a>

```yaml
  [ReplicatorLogDelivery](#cfn-msk-replicator-logdelivery-replicatorlogdelivery): {{
    ReplicatorLogDelivery}}
```

## Properties
<a name="aws-properties-msk-replicator-logdelivery-properties"></a>

`ReplicatorLogDelivery`  <a name="cfn-msk-replicator-logdelivery-replicatorlogdelivery"></a>
Configuration for replicator log delivery.
*Required*: No
*Type*: [ReplicatorLogDelivery](aws-properties-msk-replicator-replicatorlogdelivery.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
