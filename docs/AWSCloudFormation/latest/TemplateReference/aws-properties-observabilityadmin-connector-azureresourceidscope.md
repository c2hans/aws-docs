---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-azureresourceidscope.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector AzureResourceIdScope

Azure resources in one Azure Region.

## Syntax
<a name="aws-properties-observabilityadmin-connector-azureresourceidscope-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-azureresourceidscope-syntax.json"></a>

```json
{
  "[Region](#cfn-observabilityadmin-connector-azureresourceidscope-region)" : {{String}},
  "[ResourceIds](#cfn-observabilityadmin-connector-azureresourceidscope-resourceids)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-azureresourceidscope-syntax.yaml"></a>

```yaml
  [Region](#cfn-observabilityadmin-connector-azureresourceidscope-region): {{String}}
  [ResourceIds](#cfn-observabilityadmin-connector-azureresourceidscope-resourceids): {{
    - String}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-azureresourceidscope-properties"></a>

`Region`  <a name="cfn-observabilityadmin-connector-azureresourceidscope-region"></a>
The Azure Region of the resources, for example `eastus`. Required because an Azure resource ID doesn't include the Region.
*Required*: Yes
*Type*: String
*Pattern*: `^[a-z0-9]+$`
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResourceIds`  <a name="cfn-observabilityadmin-connector-azureresourceidscope-resourceids"></a>
The Azure Resource Manager IDs of the resources.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `1024 | 1000`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
