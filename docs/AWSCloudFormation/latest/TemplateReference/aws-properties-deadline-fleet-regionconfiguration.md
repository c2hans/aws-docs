---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-deadline-fleet-regionconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Deadline::Fleet RegionConfiguration

Identifies an AWS Region in which a multi-Region fleet can launch workers.

## Syntax
<a name="aws-properties-deadline-fleet-regionconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-deadline-fleet-regionconfiguration-syntax.json"></a>

```json
{
  "[Region](#cfn-deadline-fleet-regionconfiguration-region)" : {{String}}
}
```

### YAML
<a name="aws-properties-deadline-fleet-regionconfiguration-syntax.yaml"></a>

```yaml
  [Region](#cfn-deadline-fleet-regionconfiguration-region): {{String}}
```

## Properties
<a name="aws-properties-deadline-fleet-regionconfiguration-properties"></a>

`Region`  <a name="cfn-deadline-fleet-regionconfiguration-region"></a>
The AWS Region (for example, `us-west-2`) in which the fleet can launch workers.
*Required*: Yes
*Type*: String
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
