---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-glue-catalog-assetssyncconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Glue::Catalog AssetsSyncConfiguration

Configuration for synchronizing assets from the external data source.

## Syntax
<a name="aws-properties-glue-catalog-assetssyncconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-glue-catalog-assetssyncconfiguration-syntax.json"></a>

```json
{
  "[ManagedCrawlerDetails](#cfn-glue-catalog-assetssyncconfiguration-managedcrawlerdetails)" : {{ManagedCrawlerDetails}},
  "[RefreshIntervalMinutes](#cfn-glue-catalog-assetssyncconfiguration-refreshintervalminutes)" : {{Integer}},
  "[Status](#cfn-glue-catalog-assetssyncconfiguration-status)" : {{String}}
}
```

### YAML
<a name="aws-properties-glue-catalog-assetssyncconfiguration-syntax.yaml"></a>

```yaml
  [ManagedCrawlerDetails](#cfn-glue-catalog-assetssyncconfiguration-managedcrawlerdetails): {{
    ManagedCrawlerDetails}}
  [RefreshIntervalMinutes](#cfn-glue-catalog-assetssyncconfiguration-refreshintervalminutes): {{Integer}}
  [Status](#cfn-glue-catalog-assetssyncconfiguration-status): {{String}}
```

## Properties
<a name="aws-properties-glue-catalog-assetssyncconfiguration-properties"></a>

`ManagedCrawlerDetails`  <a name="cfn-glue-catalog-assetssyncconfiguration-managedcrawlerdetails"></a>
Details of the managed crawler that performs assets synchronization.
*Required*: No
*Type*: [ManagedCrawlerDetails](aws-properties-glue-catalog-managedcrawlerdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`RefreshIntervalMinutes`  <a name="cfn-glue-catalog-assetssyncconfiguration-refreshintervalminutes"></a>
How often assets are synchronized, in minutes. The minimum is 1440 (one day) and the maximum is 10080 (seven days).
*Required*: No
*Type*: Integer
*Minimum*: `15`
*Maximum*: `10080`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Status`  <a name="cfn-glue-catalog-assetssyncconfiguration-status"></a>
Whether assets synchronization is `ENABLED` or `DISABLED`.
*Required*: Yes
*Type*: String
*Allowed values*: `ENABLED | DISABLED`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
