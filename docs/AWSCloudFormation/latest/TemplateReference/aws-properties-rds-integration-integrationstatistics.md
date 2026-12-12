---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-rds-integration-integrationstatistics.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::RDS::Integration IntegrationStatistics

Statistics for an integration with an Amazon S3 Tables target, such as replication lag and table counts. The service returns them only when you describe a single integration.

## Syntax
<a name="aws-properties-rds-integration-integrationstatistics-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-rds-integration-integrationstatistics-syntax.json"></a>

```json
{
  "[ReplicationLagMilliseconds](#cfn-rds-integration-integrationstatistics-replicationlagmilliseconds)" : {{Integer}},
  "[TablesDropped](#cfn-rds-integration-integrationstatistics-tablesdropped)" : {{Integer}},
  "[TablesErrored](#cfn-rds-integration-integrationstatistics-tableserrored)" : {{Integer}},
  "[TablesReplicating](#cfn-rds-integration-integrationstatistics-tablesreplicating)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-rds-integration-integrationstatistics-syntax.yaml"></a>

```yaml
  [ReplicationLagMilliseconds](#cfn-rds-integration-integrationstatistics-replicationlagmilliseconds): {{Integer}}
  [TablesDropped](#cfn-rds-integration-integrationstatistics-tablesdropped): {{Integer}}
  [TablesErrored](#cfn-rds-integration-integrationstatistics-tableserrored): {{Integer}}
  [TablesReplicating](#cfn-rds-integration-integrationstatistics-tablesreplicating): {{Integer}}
```

## Properties
<a name="aws-properties-rds-integration-integrationstatistics-properties"></a>

`ReplicationLagMilliseconds`  <a name="cfn-rds-integration-integrationstatistics-replicationlagmilliseconds"></a>
The replication lag, in milliseconds, between the source and the Amazon S3 Tables target.
*Required*: No
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TablesDropped`  <a name="cfn-rds-integration-integrationstatistics-tablesdropped"></a>
The number of tables that the integration has dropped from replication.
*Required*: No
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TablesErrored`  <a name="cfn-rds-integration-integrationstatistics-tableserrored"></a>
The number of tables that are in an error state.
*Required*: No
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TablesReplicating`  <a name="cfn-rds-integration-integrationstatistics-tablesreplicating"></a>
The number of tables that the integration is currently replicating.
*Required*: No
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
