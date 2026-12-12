---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-customermanaged.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector CustomerManaged

<a name="aws-properties-observabilityadmin-connector-customermanaged-description"></a>The `CustomerManaged` property type specifies Property description not available. for an [AWS::ObservabilityAdmin::Connector](aws-resource-observabilityadmin-connector.md).

## Syntax
<a name="aws-properties-observabilityadmin-connector-customermanaged-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-customermanaged-syntax.json"></a>

```json
{
  "[StorageAccounts](#cfn-observabilityadmin-connector-customermanaged-storageaccounts)" : {{[ AzureFlowLogStorageAccountScope, ... ]}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-customermanaged-syntax.yaml"></a>

```yaml
  [StorageAccounts](#cfn-observabilityadmin-connector-customermanaged-storageaccounts): {{
    - AzureFlowLogStorageAccountScope}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-customermanaged-properties"></a>

`StorageAccounts`  <a name="cfn-observabilityadmin-connector-customermanaged-storageaccounts"></a>
Property description not available.
*Required*: Yes
*Type*: Array of [AzureFlowLogStorageAccountScope](aws-properties-observabilityadmin-connector-azureflowlogstorageaccountscope.md)
*Minimum*: `1`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
