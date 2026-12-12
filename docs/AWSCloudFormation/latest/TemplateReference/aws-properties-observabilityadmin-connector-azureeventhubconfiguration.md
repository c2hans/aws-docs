---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-azureeventhubconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector AzureEventHubConfiguration

Configuration of the Azure Event Hubs that the setup creates to deliver resource logs.

## Syntax
<a name="aws-properties-observabilityadmin-connector-azureeventhubconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-azureeventhubconfiguration-syntax.json"></a>

```json
{
  "[PartitionCount](#cfn-observabilityadmin-connector-azureeventhubconfiguration-partitioncount)" : {{Integer}},
  "[Tier](#cfn-observabilityadmin-connector-azureeventhubconfiguration-tier)" : {{String}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-azureeventhubconfiguration-syntax.yaml"></a>

```yaml
  [PartitionCount](#cfn-observabilityadmin-connector-azureeventhubconfiguration-partitioncount): {{Integer}}
  [Tier](#cfn-observabilityadmin-connector-azureeventhubconfiguration-tier): {{String}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-azureeventhubconfiguration-properties"></a>

`PartitionCount`  <a name="cfn-observabilityadmin-connector-azureeventhubconfiguration-partitioncount"></a>
The number of partitions in each Event Hub. The Standard tier allows 1–32 partitions and the Premium tier allows 1–100. On the Standard tier, you can't change this value after the setup creates the Event Hub.
*Required*: Yes
*Type*: Integer
*Minimum*: `1`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Tier`  <a name="cfn-observabilityadmin-connector-azureeventhubconfiguration-tier"></a>
The Event Hubs namespace tier.
*Required*: Yes
*Type*: String
*Allowed values*: `Standard | Premium`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
