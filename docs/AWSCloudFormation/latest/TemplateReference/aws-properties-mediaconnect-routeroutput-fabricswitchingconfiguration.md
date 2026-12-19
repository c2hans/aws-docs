---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routeroutput-fabricswitchingconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterOutput FabricSwitchingConfiguration

The configuration settings for switching between router inputs.

## Syntax
<a name="aws-properties-mediaconnect-routeroutput-fabricswitchingconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routeroutput-fabricswitchingconfiguration-syntax.json"></a>

```json
{
  "[Immediate](#cfn-mediaconnect-routeroutput-fabricswitchingconfiguration-immediate)" : {{Json}},
  "[KeyFrame](#cfn-mediaconnect-routeroutput-fabricswitchingconfiguration-keyframe)" : {{KeyFrameFabricSwitchingConfiguration}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routeroutput-fabricswitchingconfiguration-syntax.yaml"></a>

```yaml
  [Immediate](#cfn-mediaconnect-routeroutput-fabricswitchingconfiguration-immediate): {{Json}}
  [KeyFrame](#cfn-mediaconnect-routeroutput-fabricswitchingconfiguration-keyframe): {{
    KeyFrameFabricSwitchingConfiguration}}
```

## Properties
<a name="aws-properties-mediaconnect-routeroutput-fabricswitchingconfiguration-properties"></a>

`Immediate`  <a name="cfn-mediaconnect-routeroutput-fabricswitchingconfiguration-immediate"></a>
The switching configuration where the router output switches to the new router input immediately.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`KeyFrame`  <a name="cfn-mediaconnect-routeroutput-fabricswitchingconfiguration-keyframe"></a>
The switching configuration where the router output waits for a key frame on the new router input before it switches.
*Required*: No
*Type*: [KeyFrameFabricSwitchingConfiguration](aws-properties-mediaconnect-routeroutput-keyframefabricswitchingconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
