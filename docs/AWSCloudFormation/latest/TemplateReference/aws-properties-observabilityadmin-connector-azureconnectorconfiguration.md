---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-azureconnectorconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector AzureConnectorConfiguration

The configuration of a connector to Microsoft Azure.

## Syntax
<a name="aws-properties-observabilityadmin-connector-azureconnectorconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-azureconnectorconfiguration-syntax.json"></a>

```json
{
  "[ClientIdentifier](#cfn-observabilityadmin-connector-azureconnectorconfiguration-clientidentifier)" : {{String}},
  "[TenantIdentifier](#cfn-observabilityadmin-connector-azureconnectorconfiguration-tenantidentifier)" : {{String}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-azureconnectorconfiguration-syntax.yaml"></a>

```yaml
  [ClientIdentifier](#cfn-observabilityadmin-connector-azureconnectorconfiguration-clientidentifier): {{String}}
  [TenantIdentifier](#cfn-observabilityadmin-connector-azureconnectorconfiguration-tenantidentifier): {{String}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-azureconnectorconfiguration-properties"></a>

`ClientIdentifier`  <a name="cfn-observabilityadmin-connector-azureconnectorconfiguration-clientidentifier"></a>
The application (client) ID of the Azure app registration. The app registration must have a federated identity credential that trusts the AWS OpenID Connect (OIDC) issuer for your account.
*Required*: Yes
*Type*: String
*Pattern*: `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`
*Minimum*: `36`
*Maximum*: `36`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)

`TenantIdentifier`  <a name="cfn-observabilityadmin-connector-azureconnectorconfiguration-tenantidentifier"></a>
The ID of the Microsoft Entra ID tenant.
*Required*: Yes
*Type*: String
*Pattern*: `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$`
*Minimum*: `36`
*Maximum*: `36`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
