---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-observabilityadmin-organizationcentralizationrule-destinationprofilesconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ObservabilityAdmin::OrganizationCentralizationRule DestinationProfilesConfiguration

Configuration for centralization destination profiles, including backup settings.

## Syntax
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-destinationprofilesconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-destinationprofilesconfiguration-syntax.json"></a>

```json
{
  "[BackupConfiguration](#cfn-observabilityadmin-organizationcentralizationrule-destinationprofilesconfiguration-backupconfiguration)" : {{ProfilesBackupConfiguration}}
}
```

### YAML
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-destinationprofilesconfiguration-syntax.yaml"></a>

```yaml
  [BackupConfiguration](#cfn-observabilityadmin-organizationcentralizationrule-destinationprofilesconfiguration-backupconfiguration): {{
    ProfilesBackupConfiguration}}
```

## Properties
<a name="aws-properties-observabilityadmin-organizationcentralizationrule-destinationprofilesconfiguration-properties"></a>

`BackupConfiguration`  <a name="cfn-observabilityadmin-organizationcentralizationrule-destinationprofilesconfiguration-backupconfiguration"></a>
Configuration that defines the backup Region for the profiles backup destination.
*Required*: No
*Type*: [ProfilesBackupConfiguration](aws-properties-observabilityadmin-organizationcentralizationrule-profilesbackupconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
