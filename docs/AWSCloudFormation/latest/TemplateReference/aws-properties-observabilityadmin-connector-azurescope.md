---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-connector-azurescope.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::Connector AzureScope

The Azure resources to collect telemetry from. These are the resources found by `Subscriptions`, `Regions`, and `ResourceTypes`, optionally narrowed by `TagFilters`, plus any resources listed in `Resources`. You can specify:
+ `Subscriptions`, `Regions`, and `ResourceTypes` together
+  `Resources`
+ Both

## Syntax
<a name="aws-properties-observabilityadmin-connector-azurescope-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-connector-azurescope-syntax.json"></a>

```json
{
  "[Regions](#cfn-observabilityadmin-connector-azurescope-regions)" : {{[ String, ... ]}},
  "[Resources](#cfn-observabilityadmin-connector-azurescope-resources)" : {{[ AzureResourceIdScope, ... ]}},
  "[ResourceTypes](#cfn-observabilityadmin-connector-azurescope-resourcetypes)" : {{[ String, ... ]}},
  "[Subscriptions](#cfn-observabilityadmin-connector-azurescope-subscriptions)" : {{AzureSubscriptionScope}},
  "[TagFilters](#cfn-observabilityadmin-connector-azurescope-tagfilters)" : {{[ TagFilter, ... ]}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-connector-azurescope-syntax.yaml"></a>

```yaml
  [Regions](#cfn-observabilityadmin-connector-azurescope-regions): {{
    - String}}
  [Resources](#cfn-observabilityadmin-connector-azurescope-resources): {{
    - AzureResourceIdScope}}
  [ResourceTypes](#cfn-observabilityadmin-connector-azurescope-resourcetypes): {{
    - String}}
  [Subscriptions](#cfn-observabilityadmin-connector-azurescope-subscriptions): {{
    AzureSubscriptionScope}}
  [TagFilters](#cfn-observabilityadmin-connector-azurescope-tagfilters): {{
    - TagFilter}}
```

## Properties
<a name="aws-properties-observabilityadmin-connector-azurescope-properties"></a>

`Regions`  <a name="cfn-observabilityadmin-connector-azurescope-regions"></a>
The Azure Regions to find resources in. Required when you use `Subscriptions` and `ResourceTypes`.
*Required*: No
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `64 | 100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Resources`  <a name="cfn-observabilityadmin-connector-azurescope-resources"></a>
Specific Azure resources, listed by Azure Region.
*Required*: No
*Type*: Array of [AzureResourceIdScope](aws-properties-observabilityadmin-connector-azureresourceidscope.md)
*Minimum*: `1`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ResourceTypes`  <a name="cfn-observabilityadmin-connector-azurescope-resourcetypes"></a>
The Azure resource types to find. Required when you use `Subscriptions` and `Regions`.
*Required*: No
*Type*: Array of String
*Minimum*: `1 | 1`
*Maximum*: `256 | 100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Subscriptions`  <a name="cfn-observabilityadmin-connector-azurescope-subscriptions"></a>
The subscriptions to find resources in: all subscriptions that the connector can read, or a list of subscriptions. Required when you use `Regions` and `ResourceTypes`.
*Required*: No
*Type*: [AzureSubscriptionScope](aws-properties-observabilityadmin-connector-azuresubscriptionscope.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TagFilters`  <a name="cfn-observabilityadmin-connector-azurescope-tagfilters"></a>
Limits the resources found by `Subscriptions`, `Regions`, and `ResourceTypes` to those that have these tags. You can specify up to 50 filters.
*Required*: No
*Type*: Array of [TagFilter](aws-properties-observabilityadmin-connector-tagfilter.md)
*Minimum*: `1`
*Maximum*: `50`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
