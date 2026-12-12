---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-telemetrymanifestsource.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector TelemetryManifestSource

The resources to collect telemetry from, for one cloud provider. Specify one provider.

## Syntax
<a name="aws-properties-observabilityadmin-connector-telemetrymanifestsource-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-telemetrymanifestsource-syntax.json"></a>

```json
{
  "[Azure](#cfn-observabilityadmin-connector-telemetrymanifestsource-azure)" : {{[ AzureScopeItem, ... ]}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-telemetrymanifestsource-syntax.yaml"></a>

```yaml
  [Azure](#cfn-observabilityadmin-connector-telemetrymanifestsource-azure): {{
    - AzureScopeItem}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-telemetrymanifestsource-properties"></a>

`Azure`  <a name="cfn-observabilityadmin-connector-telemetrymanifestsource-azure"></a>
The Azure scope items. Each `AzureScopeItem` specifies a set of Azure resources and the telemetry types to collect from them. You can specify up to 100 scope items.
*Required*: No
*Type*: Array of [AzureScopeItem](aws-properties-observabilityadmin-connector-azurescopeitem.md)
*Minimum*: `1`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
