---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-flowsource-manualrtmppushnamingconfiguration.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::FlowSource ManualRtmpPushNamingConfiguration

The manual RTMP naming configuration, where you specify the application and stream names.

## Syntax
<a name="aws-properties-mediaconnect-flowsource-manualrtmppushnamingconfiguration-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-flowsource-manualrtmppushnamingconfiguration-syntax.json"></a>

```json
{
  "[ApplicationName](#cfn-mediaconnect-flowsource-manualrtmppushnamingconfiguration-applicationname)" : {{String}},
  "[StreamName](#cfn-mediaconnect-flowsource-manualrtmppushnamingconfiguration-streamname)" : {{String}}
}
```

### YAML
<a name="aws-properties-mediaconnect-flowsource-manualrtmppushnamingconfiguration-syntax.yaml"></a>

```yaml
  [ApplicationName](#cfn-mediaconnect-flowsource-manualrtmppushnamingconfiguration-applicationname): {{String}}
  [StreamName](#cfn-mediaconnect-flowsource-manualrtmppushnamingconfiguration-streamname): {{String}}
```

## Properties
<a name="aws-properties-mediaconnect-flowsource-manualrtmppushnamingconfiguration-properties"></a>

`ApplicationName`  <a name="cfn-mediaconnect-flowsource-manualrtmppushnamingconfiguration-applicationname"></a>
The name of the RTMP application. Together with the stream name, the application name forms the RTMP URL path, in the pattern `rtmp://ingestAddress/applicationName/streamName`.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StreamName`  <a name="cfn-mediaconnect-flowsource-manualrtmppushnamingconfiguration-streamname"></a>
The name of the RTMP stream. The stream name forms the final segment of the RTMP URL path.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
