---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-azuresubscriptionscope.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector AzureSubscriptionScope

The subscriptions to find resources in: all subscriptions that the connector can read, or a list of subscriptions. Specify one.

## Syntax
<a name="aws-properties-observabilityadmin-connector-azuresubscriptionscope-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-azuresubscriptionscope-syntax.json"></a>

```json
{
  "[All](#cfn-observabilityadmin-connector-azuresubscriptionscope-all)" : {{Json}},
  "[Ids](#cfn-observabilityadmin-connector-azuresubscriptionscope-ids)" : {{[ String, ... ]}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-azuresubscriptionscope-syntax.yaml"></a>

```yaml
  [All](#cfn-observabilityadmin-connector-azuresubscriptionscope-all): {{Json}}
  [Ids](#cfn-observabilityadmin-connector-azuresubscriptionscope-ids): {{
    - String}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-azuresubscriptionscope-properties"></a>

`All`  <a name="cfn-observabilityadmin-connector-azuresubscriptionscope-all"></a>
All subscriptions that Azure role-based access control (Azure RBAC) allows the connector to read. Subscriptions that the connector can read later are included automatically.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Ids`  <a name="cfn-observabilityadmin-connector-azuresubscriptionscope-ids"></a>
A list of 1–1000 subscription IDs.
*Required*: No
*Type*: Array of String
*Minimum*: `36 | 1`
*Maximum*: `36 | 1000`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
