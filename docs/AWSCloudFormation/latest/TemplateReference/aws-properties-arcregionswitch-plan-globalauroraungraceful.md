---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-arcregionswitch-plan-globalauroraungraceful.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::ARCRegionSwitch::Plan GlobalAuroraUngraceful

Configuration for an Aurora global database execution block in ungraceful mode.

## Syntax
<a name="aws-properties-arcregionswitch-plan-globalauroraungraceful-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-arcregionswitch-plan-globalauroraungraceful-syntax.json"></a>

```json
{
  "[Ungraceful](#cfn-arcregionswitch-plan-globalauroraungraceful-ungraceful)" : {{String}}
}
```

### YAML
<a name="aws-properties-arcregionswitch-plan-globalauroraungraceful-syntax.yaml"></a>

```yaml
  [Ungraceful](#cfn-arcregionswitch-plan-globalauroraungraceful-ungraceful): {{String}}
```

## Properties
<a name="aws-properties-arcregionswitch-plan-globalauroraungraceful-properties"></a>

`Ungraceful`  <a name="cfn-arcregionswitch-plan-globalauroraungraceful-ungraceful"></a>
The behavior that the execution block uses in ungraceful mode. The following value is valid:
+ `failover` - Calls `FailoverGlobalCluster` with `AllowDataLoss` set to `true`, which might cause data loss.
*Required*: No
*Type*: String
*Allowed values*: `failover`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
