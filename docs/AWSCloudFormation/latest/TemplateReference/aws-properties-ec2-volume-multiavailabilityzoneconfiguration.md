---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-ec2-volume-multiavailabilityzoneconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::EC2::Volume MultiAvailabilityZoneConfiguration

<a name="aws-properties-ec2-volume-multiavailabilityzoneconfiguration-description"></a>The `MultiAvailabilityZoneConfiguration` property type specifies Property description not available. for an [AWS::EC2::Volume](aws-resource-ec2-volume.md).

## Syntax
<a name="aws-properties-ec2-volume-multiavailabilityzoneconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-ec2-volume-multiavailabilityzoneconfiguration-syntax.json"></a>

```json
{
  "[ConfigurationType](#cfn-ec2-volume-multiavailabilityzoneconfiguration-configurationtype)" : {{String}},
  "[ForceDetachStandby](#cfn-ec2-volume-multiavailabilityzoneconfiguration-forcedetachstandby)" : {{Boolean}},
  "[StandbyAvailabilityZones](#cfn-ec2-volume-multiavailabilityzoneconfiguration-standbyavailabilityzones)" : {{[ StandbyAvailabilityZone, ... ]}}
}
```

### YAML
<a name="aws-properties-ec2-volume-multiavailabilityzoneconfiguration-syntax.yaml"></a>

```yaml
  [ConfigurationType](#cfn-ec2-volume-multiavailabilityzoneconfiguration-configurationtype): {{String}}
  [ForceDetachStandby](#cfn-ec2-volume-multiavailabilityzoneconfiguration-forcedetachstandby): {{Boolean}}
  [StandbyAvailabilityZones](#cfn-ec2-volume-multiavailabilityzoneconfiguration-standbyavailabilityzones): {{
    - StandbyAvailabilityZone}}
```

## Properties
<a name="aws-properties-ec2-volume-multiavailabilityzoneconfiguration-properties"></a>

`ConfigurationType`  <a name="cfn-ec2-volume-multiavailabilityzoneconfiguration-configurationtype"></a>
Property description not available.
*Required*: No
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ForceDetachStandby`  <a name="cfn-ec2-volume-multiavailabilityzoneconfiguration-forcedetachstandby"></a>
Property description not available.
*Required*: No
*Type*: Boolean
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StandbyAvailabilityZones`  <a name="cfn-ec2-volume-multiavailabilityzoneconfiguration-standbyavailabilityzones"></a>
Property description not available.
*Required*: No
*Type*: Array of [StandbyAvailabilityZone](aws-properties-ec2-volume-standbyavailabilityzone.md)
*Minimum*: `1`
*Maximum*: `1`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
