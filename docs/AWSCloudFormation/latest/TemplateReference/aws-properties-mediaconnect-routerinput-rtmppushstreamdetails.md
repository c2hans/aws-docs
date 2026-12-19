---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routerinput-rtmppushstreamdetails.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterInput RtmpPushStreamDetails

Configuration details for an RTMP (Real-Time Messaging Protocol) router input stream, including the application and stream names.

## Syntax
<a name="aws-properties-mediaconnect-routerinput-rtmppushstreamdetails-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routerinput-rtmppushstreamdetails-syntax.json"></a>

```json
{
  "[ApplicationName](#cfn-mediaconnect-routerinput-rtmppushstreamdetails-applicationname)" : {{String}},
  "[StreamName](#cfn-mediaconnect-routerinput-rtmppushstreamdetails-streamname)" : {{String}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routerinput-rtmppushstreamdetails-syntax.yaml"></a>

```yaml
  [ApplicationName](#cfn-mediaconnect-routerinput-rtmppushstreamdetails-applicationname): {{String}}
  [StreamName](#cfn-mediaconnect-routerinput-rtmppushstreamdetails-streamname): {{String}}
```

## Properties
<a name="aws-properties-mediaconnect-routerinput-rtmppushstreamdetails-properties"></a>

`ApplicationName`  <a name="cfn-mediaconnect-routerinput-rtmppushstreamdetails-applicationname"></a>
The name of the RTMP application.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`StreamName`  <a name="cfn-mediaconnect-routerinput-rtmppushstreamdetails-streamname"></a>
The name of the RTMP stream.
*Required*: Yes
*Type*: String
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
