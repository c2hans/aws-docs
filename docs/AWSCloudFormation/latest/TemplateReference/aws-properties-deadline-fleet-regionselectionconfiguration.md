---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-deadline-fleet-regionselectionconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Deadline::Fleet RegionSelectionConfiguration

Configures multi-Region selection using an explicit list of additional AWS Regions, beyond the Region of the fleet's farm.

## Syntax
<a name="aws-properties-deadline-fleet-regionselectionconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-deadline-fleet-regionselectionconfiguration-syntax.json"></a>

```json
{
  "[Regions](#cfn-deadline-fleet-regionselectionconfiguration-regions)" : {{[ RegionConfiguration, ... ]}}
}
```

### YAML
<a name="aws-properties-deadline-fleet-regionselectionconfiguration-syntax.yaml"></a>

```yaml
  [Regions](#cfn-deadline-fleet-regionselectionconfiguration-regions): {{
    - RegionConfiguration}}
```

## Properties
<a name="aws-properties-deadline-fleet-regionselectionconfiguration-properties"></a>

`Regions`  <a name="cfn-deadline-fleet-regionselectionconfiguration-regions"></a>
The list of additional AWS Regions in which the fleet can launch workers. Each entry identifies one Region. To make the fleet single-Region, omit `multiRegionConfiguration`.
*Required*: Yes
*Type*: Array of [RegionConfiguration](aws-properties-deadline-fleet-regionconfiguration.md)
*Minimum*: `1`
*Maximum*: `100`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
