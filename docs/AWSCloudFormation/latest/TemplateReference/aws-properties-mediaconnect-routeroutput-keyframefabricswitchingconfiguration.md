---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routeroutput-keyframefabricswitchingconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterOutput KeyFrameFabricSwitchingConfiguration

The switching configuration where the router output waits for a key frame on the new router input before it switches.

## Syntax
<a name="aws-properties-mediaconnect-routeroutput-keyframefabricswitchingconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routeroutput-keyframefabricswitchingconfiguration-syntax.json"></a>

```json
{
  "[KeyFrameWaitMilliseconds](#cfn-mediaconnect-routeroutput-keyframefabricswitchingconfiguration-keyframewaitmilliseconds)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routeroutput-keyframefabricswitchingconfiguration-syntax.yaml"></a>

```yaml
  [KeyFrameWaitMilliseconds](#cfn-mediaconnect-routeroutput-keyframefabricswitchingconfiguration-keyframewaitmilliseconds): {{Integer}}
```

## Properties
<a name="aws-properties-mediaconnect-routeroutput-keyframefabricswitchingconfiguration-properties"></a>

`KeyFrameWaitMilliseconds`  <a name="cfn-mediaconnect-routeroutput-keyframefabricswitchingconfiguration-keyframewaitmilliseconds"></a>
The maximum time, in milliseconds, that the router output waits for a key frame on the new input before it switches. Set this value to at least the GOP (Group of Pictures) duration of your content, which your upstream encoder determines. If the wait time is shorter than the GOP duration, MediaConnect makes a best effort to switch without a key frame. The default is 3000.
*Required*: No
*Type*: Integer
*Minimum*: `0`
*Maximum*: `10000`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
