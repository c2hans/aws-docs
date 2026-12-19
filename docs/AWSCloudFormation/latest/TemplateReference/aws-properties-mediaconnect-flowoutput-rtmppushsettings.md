---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-flowoutput-rtmppushsettings.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::FlowOutput RtmpPushSettings

The settings for an output that pushes a stream to a destination using the RTMP (Real-Time Messaging Protocol) protocol, or RTMPS (RTMP over TLS) when TLS encryption is specified. These settings include the application and stream names, and optional TLS encryption configuration.

## Syntax
<a name="aws-properties-mediaconnect-flowoutput-rtmppushsettings-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-flowoutput-rtmppushsettings-syntax.json"></a>

```json
{
  "[ApplicationName](#cfn-mediaconnect-flowoutput-rtmppushsettings-applicationname)" : {{String}},
  "[StreamName](#cfn-mediaconnect-flowoutput-rtmppushsettings-streamname)" : {{String}},
  "[TlsEncryption](#cfn-mediaconnect-flowoutput-rtmppushsettings-tlsencryption)" : {{TlsEncryption}}
}
```

### YAML
<a name="aws-properties-mediaconnect-flowoutput-rtmppushsettings-syntax.yaml"></a>

```yaml
  [ApplicationName](#cfn-mediaconnect-flowoutput-rtmppushsettings-applicationname): {{String}}
  [StreamName](#cfn-mediaconnect-flowoutput-rtmppushsettings-streamname): {{String}}
  [TlsEncryption](#cfn-mediaconnect-flowoutput-rtmppushsettings-tlsencryption): {{
    TlsEncryption}}
```

## Properties
<a name="aws-properties-mediaconnect-flowoutput-rtmppushsettings-properties"></a>

`ApplicationName`  <a name="cfn-mediaconnect-flowoutput-rtmppushsettings-applicationname"></a>
The name of the RTMP application on the destination server. Together with the stream name, the application name forms the RTMP URL path, in the pattern `rtmp://destinationAddress/applicationName/streamName`.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StreamName`  <a name="cfn-mediaconnect-flowoutput-rtmppushsettings-streamname"></a>
The name of the RTMP stream that the output publishes to the destination application. The stream name forms the final segment of the RTMP URL path.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`TlsEncryption`  <a name="cfn-mediaconnect-flowoutput-rtmppushsettings-tlsencryption"></a>
The TLS encryption settings for the output. When you specify these settings, the output uses RTMPS (RTMP over TLS) to establish a secure, encrypted connection to the destination server.
*Required*: No
*Type*: [TlsEncryption](aws-properties-mediaconnect-flowoutput-tlsencryption.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
