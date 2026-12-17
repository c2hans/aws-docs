---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-odb-autonomousdatabase-crossregiondataguardconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ODB::AutonomousDatabase CrossRegionDataGuardConfiguration

The configuration for creating an Autonomous Database as a cross-Region Oracle Data Guard peer.

## Syntax
<a name="aws-properties-odb-autonomousdatabase-crossregiondataguardconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-odb-autonomousdatabase-crossregiondataguardconfiguration-syntax.json"></a>

```json
{
  "[SourceAutonomousDatabaseArn](#cfn-odb-autonomousdatabase-crossregiondataguardconfiguration-sourceautonomousdatabasearn)" : {{String}}
}
```

### YAML
<a name="aws-properties-odb-autonomousdatabase-crossregiondataguardconfiguration-syntax.yaml"></a>

```yaml
  [SourceAutonomousDatabaseArn](#cfn-odb-autonomousdatabase-crossregiondataguardconfiguration-sourceautonomousdatabasearn): {{String}}
```

## Properties
<a name="aws-properties-odb-autonomousdatabase-crossregiondataguardconfiguration-properties"></a>

`SourceAutonomousDatabaseArn`  <a name="cfn-odb-autonomousdatabase-crossregiondataguardconfiguration-sourceautonomousdatabasearn"></a>
The Amazon Resource Name (ARN) of the source Autonomous Database for the cross-Region Oracle Data Guard configuration.
*Required*: Yes
*Type*: String
*Minimum*: `20`
*Maximum*: `2048`
*Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
