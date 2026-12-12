---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-telemetrymanifest.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector TelemetryManifest

Declares which resources in a cloud provider to collect telemetry from and which telemetry types to collect.

## Syntax
<a name="aws-properties-observabilityadmin-connector-telemetrymanifest-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-telemetrymanifest-syntax.json"></a>

```json
{
  "[Infrastructure](#cfn-observabilityadmin-connector-telemetrymanifest-infrastructure)" : {{TelemetryManifestInfrastructure}},
  "[Source](#cfn-observabilityadmin-connector-telemetrymanifest-source)" : {{TelemetryManifestSource}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-telemetrymanifest-syntax.yaml"></a>

```yaml
  [Infrastructure](#cfn-observabilityadmin-connector-telemetrymanifest-infrastructure): {{
    TelemetryManifestInfrastructure}}
  [Source](#cfn-observabilityadmin-connector-telemetrymanifest-source): {{
    TelemetryManifestSource}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-telemetrymanifest-properties"></a>

`Infrastructure`  <a name="cfn-observabilityadmin-connector-telemetrymanifest-infrastructure"></a>
The choices for the infrastructure that the setup creates in your cloud provider, such as the subscription that contains the Event Hubs and their size. If you omit this value, the setup uses default settings. If an `AzureScopeItem` collects `ResourceLogs`, you must specify at least the Azure `SubscriptionId`.
*Required*: No
*Type*: [TelemetryManifestInfrastructure](aws-properties-observabilityadmin-connector-telemetrymanifestinfrastructure.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Source`  <a name="cfn-observabilityadmin-connector-telemetrymanifest-source"></a>
The resources to collect telemetry from and the telemetry types to collect.
*Required*: Yes
*Type*: [TelemetryManifestSource](aws-properties-observabilityadmin-connector-telemetrymanifestsource.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
