---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-organizationcentralizationrule-sourceprofilesconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::OrganizationCentralizationRule SourceProfilesConfiguration

Configuration for selecting source profiles for centralization.

## Syntax
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-sourceprofilesconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-sourceprofilesconfiguration-syntax.json"></a>

```json
{
  "[ProfilesSelectionCriteria](#cfn-observabilityadmin-organizationcentralizationrule-sourceprofilesconfiguration-profilesselectioncriteria)" : {{String}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-sourceprofilesconfiguration-syntax.yaml"></a>

```yaml
  [ProfilesSelectionCriteria](#cfn-observabilityadmin-organizationcentralizationrule-sourceprofilesconfiguration-profilesselectioncriteria): {{String}}
```

## Properties
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-sourceprofilesconfiguration-properties"></a>

`ProfilesSelectionCriteria`  <a name="cfn-observabilityadmin-organizationcentralizationrule-sourceprofilesconfiguration-profilesselectioncriteria"></a>
The filter expression that selects which source profiles to centralize.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `2000`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
