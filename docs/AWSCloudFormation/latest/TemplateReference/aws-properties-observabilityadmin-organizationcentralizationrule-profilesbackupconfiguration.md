---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-organizationcentralizationrule-profilesbackupconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::OrganizationCentralizationRule ProfilesBackupConfiguration

Configuration for backing up centralized profiles data to a secondary Region.

## Syntax
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-profilesbackupconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-profilesbackupconfiguration-syntax.json"></a>

```json
{
  "[Region](#cfn-observabilityadmin-organizationcentralizationrule-profilesbackupconfiguration-region)" : {{String}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-profilesbackupconfiguration-syntax.yaml"></a>

```yaml
  [Region](#cfn-observabilityadmin-organizationcentralizationrule-profilesbackupconfiguration-region): {{String}}
```

## Properties
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-profilesbackupconfiguration-properties"></a>

`Region`  <a name="cfn-observabilityadmin-organizationcentralizationrule-profilesbackupconfiguration-region"></a>
The backup Region for profiles, within the primary destination account, to which the service centralizes profiles data.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
