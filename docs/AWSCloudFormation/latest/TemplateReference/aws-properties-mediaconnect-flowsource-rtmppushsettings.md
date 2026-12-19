---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-flowsource-rtmppushsettings.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::FlowSource RtmpPushSettings

The settings for the RTMP (Real-Time Messaging Protocol) source.

## Syntax
<a name="aws-properties-mediaconnect-flowsource-rtmppushsettings-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-flowsource-rtmppushsettings-syntax.json"></a>

```json
{
  "[NamingConfiguration](#cfn-mediaconnect-flowsource-rtmppushsettings-namingconfiguration)" : {{RtmpPushNamingConfiguration}}
}
```

### YAML
<a name="aws-properties-mediaconnect-flowsource-rtmppushsettings-syntax.yaml"></a>

```yaml
  [NamingConfiguration](#cfn-mediaconnect-flowsource-rtmppushsettings-namingconfiguration): {{
    RtmpPushNamingConfiguration}}
```

## Properties
<a name="aws-properties-mediaconnect-flowsource-rtmppushsettings-properties"></a>

`NamingConfiguration`  <a name="cfn-mediaconnect-flowsource-rtmppushsettings-namingconfiguration"></a>
The configuration settings for the application and stream names.
*Required*: Yes
*Type*: [RtmpPushNamingConfiguration](aws-properties-mediaconnect-flowsource-rtmppushnamingconfiguration.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
