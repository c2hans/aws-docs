---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-telemetrymanifestinfrastructure.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector TelemetryManifestInfrastructure

The choices for the infrastructure that the setup creates. Specify one provider, which must match the provider in `Source`.

## Syntax
<a name="aws-properties-observabilityadmin-connector-telemetrymanifestinfrastructure-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-telemetrymanifestinfrastructure-syntax.json"></a>

```json
{
  "[Azure](#cfn-observabilityadmin-connector-telemetrymanifestinfrastructure-azure)" : {{AzureInfrastructure}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-telemetrymanifestinfrastructure-syntax.yaml"></a>

```yaml
  [Azure](#cfn-observabilityadmin-connector-telemetrymanifestinfrastructure-azure): {{
    AzureInfrastructure}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-telemetrymanifestinfrastructure-properties"></a>

`Azure`  <a name="cfn-observabilityadmin-connector-telemetrymanifestinfrastructure-azure"></a>
The choices for the Azure infrastructure that the setup creates.
*Required*: No
*Type*: [AzureInfrastructure](aws-properties-observabilityadmin-connector-azureinfrastructure.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
