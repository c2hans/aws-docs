---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-azureinfrastructure.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector AzureInfrastructure

The choices for the Azure infrastructure that the setup creates.

## Syntax
<a name="aws-properties-observabilityadmin-connector-azureinfrastructure-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-azureinfrastructure-syntax.json"></a>

```json
{
  "[EventHubs](#cfn-observabilityadmin-connector-azureinfrastructure-eventhubs)" : {{[ AzureEventHubConfiguration, ... ]}},
  "[FlowLogs](#cfn-observabilityadmin-connector-azureinfrastructure-flowlogs)" : {{AzureFlowLogsInfrastructure}},
  "[SubscriptionId](#cfn-observabilityadmin-connector-azureinfrastructure-subscriptionid)" : {{String}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-azureinfrastructure-syntax.yaml"></a>

```yaml
  [EventHubs](#cfn-observabilityadmin-connector-azureinfrastructure-eventhubs): {{
    - AzureEventHubConfiguration}}
  [FlowLogs](#cfn-observabilityadmin-connector-azureinfrastructure-flowlogs): {{
    AzureFlowLogsInfrastructure}}
  [SubscriptionId](#cfn-observabilityadmin-connector-azureinfrastructure-subscriptionid): {{String}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-azureinfrastructure-properties"></a>

`EventHubs`  <a name="cfn-observabilityadmin-connector-azureinfrastructure-eventhubs"></a>
The Event Hubs configuration. Specify exactly one entry, which applies to the Event Hubs in every Azure Region. This value applies only if an `AzureScopeItem` collects `ResourceLogs`. If you omit it, the setup uses default settings.
*Required*: No
*Type*: Array of [AzureEventHubConfiguration](aws-properties-observabilityadmin-connector-azureeventhubconfiguration.md)
*Minimum*: `1`
*Maximum*: `1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`FlowLogs`  <a name="cfn-observabilityadmin-connector-azureinfrastructure-flowlogs"></a>
The location of your Flow Logs. You must specify this value if an `AzureScopeItem` collects `FlowLogs`, and you can specify it only in that case.
*Required*: No
*Type*: [AzureFlowLogsInfrastructure](aws-properties-observabilityadmin-connector-azureflowlogsinfrastructure.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SubscriptionId`  <a name="cfn-observabilityadmin-connector-azureinfrastructure-subscriptionid"></a>
The Azure subscription in which the setup creates the Event Hubs namespaces and, for `AwsManaged` Flow Logs, the Storage Accounts. You must specify this value if an `AzureScopeItem` collects `ResourceLogs`, or if you specify `EventHubs` or `AwsManaged` Flow Logs.
*Required*: No
*Type*: String
*Pattern*: `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`
*Minimum*: `36`
*Maximum*: `36`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
