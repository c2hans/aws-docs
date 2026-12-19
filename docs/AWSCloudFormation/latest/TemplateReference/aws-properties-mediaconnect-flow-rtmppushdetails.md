---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-flow-rtmppushdetails.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::Flow RtmpPushDetails

The read-only details for the RTMP (Real-Time Messaging Protocol) source.

## Syntax
<a name="aws-properties-mediaconnect-flow-rtmppushdetails-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-flow-rtmppushdetails-syntax.json"></a>

```json
{
  "[ApplicationName](#cfn-mediaconnect-flow-rtmppushdetails-applicationname)" : {{String}},
  "[StreamName](#cfn-mediaconnect-flow-rtmppushdetails-streamname)" : {{String}}
}
```

### YAML
<a name="aws-properties-mediaconnect-flow-rtmppushdetails-syntax.yaml"></a>

```yaml
  [ApplicationName](#cfn-mediaconnect-flow-rtmppushdetails-applicationname): {{String}}
  [StreamName](#cfn-mediaconnect-flow-rtmppushdetails-streamname): {{String}}
```

## Properties
<a name="aws-properties-mediaconnect-flow-rtmppushdetails-properties"></a>

`ApplicationName`  <a name="cfn-mediaconnect-flow-rtmppushdetails-applicationname"></a>
The name of the RTMP application. Together with the stream name, the application name forms the RTMP URL path, in the pattern `rtmp://ingestAddress/applicationName/streamName`.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StreamName`  <a name="cfn-mediaconnect-flow-rtmppushdetails-streamname"></a>
The name of the RTMP stream. The stream name forms the final segment of the RTMP URL path.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
