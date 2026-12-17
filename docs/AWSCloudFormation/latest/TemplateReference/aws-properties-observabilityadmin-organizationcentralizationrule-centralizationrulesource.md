---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-organizationcentralizationrule-centralizationrulesource.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::OrganizationCentralizationRule CentralizationRuleSource

Configuration specifying the source of telemetry data to be centralized.

## Syntax
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-centralizationrulesource-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-centralizationrulesource-syntax.json"></a>

```json
{
  "[Regions](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-regions)" : {{[ String, ... ]}},
  "[Scope](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-scope)" : {{String}},
  "[SourceLogsConfiguration](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-sourcelogsconfiguration)" : {{SourceLogsConfiguration}},
  "[SourceMetricsConfiguration](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-sourcemetricsconfiguration)" : {{SourceMetricsConfiguration}},
  "[SourceProfilesConfiguration](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-sourceprofilesconfiguration)" : {{SourceProfilesConfiguration}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-centralizationrulesource-syntax.yaml"></a>

```yaml
  [Regions](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-regions): {{
    - String}}
  [Scope](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-scope): {{String}}
  [SourceLogsConfiguration](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-sourcelogsconfiguration): {{
    SourceLogsConfiguration}}
  [SourceMetricsConfiguration](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-sourcemetricsconfiguration): {{
    SourceMetricsConfiguration}}
  [SourceProfilesConfiguration](#cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-sourceprofilesconfiguration): {{
    SourceProfilesConfiguration}}
```

## Properties
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-centralizationrulesource-properties"></a>

`Regions`  <a name="cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-regions"></a>
The list of source regions from which telemetry data should be centralized.
*Required*: Yes
*Type*: Array of String
*Minimum*: `1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Scope`  <a name="cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-scope"></a>
The organizational scope from which telemetry data should be centralized, specified using organization id, accounts or organizational unit ids.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `2000`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceLogsConfiguration`  <a name="cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-sourcelogsconfiguration"></a>
Log specific configuration for centralization source log groups.
*Required*: No
*Type*: [SourceLogsConfiguration](aws-properties-observabilityadmin-organizationcentralizationrule-sourcelogsconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceMetricsConfiguration`  <a name="cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-sourcemetricsconfiguration"></a>
Metric specific configuration for centralization source metrics.
*Required*: No
*Type*: [SourceMetricsConfiguration](aws-properties-observabilityadmin-organizationcentralizationrule-sourcemetricsconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceProfilesConfiguration`  <a name="cfn-observabilityadmin-organizationcentralizationrule-centralizationrulesource-sourceprofilesconfiguration"></a>
Profile-specific configuration for centralization source profiles.
*Required*: No
*Type*: [SourceProfilesConfiguration](aws-properties-observabilityadmin-organizationcentralizationrule-sourceprofilesconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
