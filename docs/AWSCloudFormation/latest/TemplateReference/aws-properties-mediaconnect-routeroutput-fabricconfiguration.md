---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routeroutput-fabricconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterOutput FabricConfiguration

The fabric configuration settings for the router output.

## Syntax
<a name="aws-properties-mediaconnect-routeroutput-fabricconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routeroutput-fabricconfiguration-syntax.json"></a>

```json
{
  "[RecoveryLatencyMode](#cfn-mediaconnect-routeroutput-fabricconfiguration-recoverylatencymode)" : {{String}},
  "[SwitchingConfiguration](#cfn-mediaconnect-routeroutput-fabricconfiguration-switchingconfiguration)" : {{FabricSwitchingConfiguration}},
  "[SwitchingMode](#cfn-mediaconnect-routeroutput-fabricconfiguration-switchingmode)" : {{String}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routeroutput-fabricconfiguration-syntax.yaml"></a>

```yaml
  [RecoveryLatencyMode](#cfn-mediaconnect-routeroutput-fabricconfiguration-recoverylatencymode): {{String}}
  [SwitchingConfiguration](#cfn-mediaconnect-routeroutput-fabricconfiguration-switchingconfiguration): {{
    FabricSwitchingConfiguration}}
  [SwitchingMode](#cfn-mediaconnect-routeroutput-fabricconfiguration-switchingmode): {{String}}
```

## Properties
<a name="aws-properties-mediaconnect-routeroutput-fabricconfiguration-properties"></a>

`RecoveryLatencyMode`  <a name="cfn-mediaconnect-routeroutput-fabricconfiguration-recoverylatencymode"></a>
The recovery latency mode for the router fabric connection. Valid values include the following:
+ `BALANCED` (default) – Optimizes for stream quality.
+ `LOW_LATENCY` – Reduces latency at the potential cost of stream quality under adverse network conditions.
*Required*: Yes
*Type*: String
*Allowed values*: `BALANCED | LOW_LATENCY`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SwitchingConfiguration`  <a name="cfn-mediaconnect-routeroutput-fabricconfiguration-switchingconfiguration"></a>
The configuration settings for the switching mode.
*Required*: No
*Type*: [FabricSwitchingConfiguration](aws-properties-mediaconnect-routeroutput-fabricswitchingconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SwitchingMode`  <a name="cfn-mediaconnect-routeroutput-fabricconfiguration-switchingmode"></a>
The switching mode that the router output uses when it switches to a new router input. Valid values include the following:
+ `IMMEDIATE` (default) – Switches to the new router input immediately.
+ `KEY_FRAME` – Waits for a key frame on the new router input before it switches.
If you specify it, it must match the switching configuration.
*Required*: No
*Type*: String
*Allowed values*: `IMMEDIATE | KEY_FRAME`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
