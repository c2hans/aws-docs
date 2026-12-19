---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-flow-rtmppushnamingconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::Flow RtmpPushNamingConfiguration

The configuration settings for the RTMP (Real-Time Messaging Protocol) application and stream names.

## Syntax
<a name="aws-properties-mediaconnect-flow-rtmppushnamingconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-flow-rtmppushnamingconfiguration-syntax.json"></a>

```json
{
  "[Automatic](#cfn-mediaconnect-flow-rtmppushnamingconfiguration-automatic)" : {{Json}},
  "[Manual](#cfn-mediaconnect-flow-rtmppushnamingconfiguration-manual)" : {{ManualRtmpPushNamingConfiguration}}
}
```

### YAML
<a name="aws-properties-mediaconnect-flow-rtmppushnamingconfiguration-syntax.yaml"></a>

```yaml
  [Automatic](#cfn-mediaconnect-flow-rtmppushnamingconfiguration-automatic): {{Json}}
  [Manual](#cfn-mediaconnect-flow-rtmppushnamingconfiguration-manual): {{
    ManualRtmpPushNamingConfiguration}}
```

## Properties
<a name="aws-properties-mediaconnect-flow-rtmppushnamingconfiguration-properties"></a>

`Automatic`  <a name="cfn-mediaconnect-flow-rtmppushnamingconfiguration-automatic"></a>
The naming configuration where MediaConnect generates the application and stream names.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Manual`  <a name="cfn-mediaconnect-flow-rtmppushnamingconfiguration-manual"></a>
The naming configuration where you specify the application and stream names.
*Required*: No
*Type*: [ManualRtmpPushNamingConfiguration](aws-properties-mediaconnect-flow-manualrtmppushnamingconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
