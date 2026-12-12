---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-azureflowlogstorageaccountscope.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector AzureFlowLogStorageAccountScope

The Azure Storage Accounts in one Azure Region that store Flow Logs.

## Syntax
<a name="aws-properties-observabilityadmin-connector-azureflowlogstorageaccountscope-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-azureflowlogstorageaccountscope-syntax.json"></a>

```json
{
  "[Region](#cfn-observabilityadmin-connector-azureflowlogstorageaccountscope-region)" : {{String}},
  "[StorageAccountIds](#cfn-observabilityadmin-connector-azureflowlogstorageaccountscope-storageaccountids)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-azureflowlogstorageaccountscope-syntax.yaml"></a>

```yaml
  [Region](#cfn-observabilityadmin-connector-azureflowlogstorageaccountscope-region): {{String}}
  [StorageAccountIds](#cfn-observabilityadmin-connector-azureflowlogstorageaccountscope-storageaccountids): {{
    - String}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-azureflowlogstorageaccountscope-properties"></a>

`Region`  <a name="cfn-observabilityadmin-connector-azureflowlogstorageaccountscope-region"></a>
The Azure Region of the Storage Accounts, for example `eastus`.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-z0-9]+$`
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StorageAccountIds`  <a name="cfn-observabilityadmin-connector-azureflowlogstorageaccountscope-storageaccountids"></a>
The Azure Resource Manager IDs of the Storage Accounts.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `1024 | 100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
