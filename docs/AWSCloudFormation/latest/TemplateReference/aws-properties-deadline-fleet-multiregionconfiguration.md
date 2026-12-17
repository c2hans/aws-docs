---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-deadline-fleet-multiregionconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Deadline::Fleet MultiRegionConfiguration

Defines how a multi-Region service managed Amazon EC2 fleet selects the AWS Regions in which it launches workers.

## Syntax
<a name="aws-properties-deadline-fleet-multiregionconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-deadline-fleet-multiregionconfiguration-syntax.json"></a>

```json
{
  "[RegionSelection](#cfn-deadline-fleet-multiregionconfiguration-regionselection)" : {{RegionSelectionConfiguration}}
}
```

### YAML
<a name="aws-properties-deadline-fleet-multiregionconfiguration-syntax.yaml"></a>

```yaml
  [RegionSelection](#cfn-deadline-fleet-multiregionconfiguration-regionselection): {{
    RegionSelectionConfiguration}}
```

## Properties
<a name="aws-properties-deadline-fleet-multiregionconfiguration-properties"></a>

`RegionSelection`  <a name="cfn-deadline-fleet-multiregionconfiguration-regionselection"></a>
Specifies the AWS Regions in which the fleet can launch workers in addition to the Region of the fleet's farm.
*Required*: Yes
*Type*: [RegionSelectionConfiguration](aws-properties-deadline-fleet-regionselectionconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
