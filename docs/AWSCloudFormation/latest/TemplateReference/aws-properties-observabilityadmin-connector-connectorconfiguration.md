---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-connectorconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector ConnectorConfiguration

The configuration for connecting to a third-party cloud provider. Specify one provider.

## Syntax
<a name="aws-properties-observabilityadmin-connector-connectorconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-connectorconfiguration-syntax.json"></a>

```json
{
  "[Azure](#cfn-observabilityadmin-connector-connectorconfiguration-azure)" : {{AzureConnectorConfiguration}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-connectorconfiguration-syntax.yaml"></a>

```yaml
  [Azure](#cfn-observabilityadmin-connector-connectorconfiguration-azure): {{
    AzureConnectorConfiguration}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-connectorconfiguration-properties"></a>

`Azure`  <a name="cfn-observabilityadmin-connector-connectorconfiguration-azure"></a>
The configuration of a connector to Microsoft Azure.
*Required*: No
*Type*: [AzureConnectorConfiguration](aws-properties-observabilityadmin-connector-azureconnectorconfiguration.md)
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
