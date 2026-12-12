---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-azurescopeitem.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector AzureScopeItem

The telemetry types to collect from a set of Azure resources.

## Syntax
<a name="aws-properties-observabilityadmin-connector-azurescopeitem-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-azurescopeitem-syntax.json"></a>

```json
{
  "[Scope](#cfn-observabilityadmin-connector-azurescopeitem-scope)" : {{AzureScope}},
  "[TelemetryTypes](#cfn-observabilityadmin-connector-azurescopeitem-telemetrytypes)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-azurescopeitem-syntax.yaml"></a>

```yaml
  [Scope](#cfn-observabilityadmin-connector-azurescopeitem-scope): {{
    AzureScope}}
  [TelemetryTypes](#cfn-observabilityadmin-connector-azurescopeitem-telemetrytypes): {{
    - String}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-azurescopeitem-properties"></a>

`Scope`  <a name="cfn-observabilityadmin-connector-azurescopeitem-scope"></a>
The Azure resources to collect telemetry from.
*Required*: Yes
*Type*: [AzureScope](aws-properties-observabilityadmin-connector-azurescope.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TelemetryTypes`  <a name="cfn-observabilityadmin-connector-azurescopeitem-telemetrytypes"></a>
The telemetry types to collect.
*Required*: Yes
*Type*: Array of String
*Allowed values*: `ResourceLogs | Metrics | FlowLogs`
*Minimum*: `1`
*Maximum*: `3`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
