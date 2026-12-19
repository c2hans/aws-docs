---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routerinput-standardrouterinputstreamdetails.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterInput StandardRouterInputStreamDetails

Configuration details for a standard router input stream type.

## Syntax
<a name="aws-properties-mediaconnect-routerinput-standardrouterinputstreamdetails-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routerinput-standardrouterinputstreamdetails-syntax.json"></a>

```json
{
  "[RtmpPush](#cfn-mediaconnect-routerinput-standardrouterinputstreamdetails-rtmppush)" : {{RtmpPushStreamDetails}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routerinput-standardrouterinputstreamdetails-syntax.yaml"></a>

```yaml
  [RtmpPush](#cfn-mediaconnect-routerinput-standardrouterinputstreamdetails-rtmppush): {{
    RtmpPushStreamDetails}}
```

## Properties
<a name="aws-properties-mediaconnect-routerinput-standardrouterinputstreamdetails-properties"></a>

`RtmpPush`  <a name="cfn-mediaconnect-routerinput-standardrouterinputstreamdetails-rtmppush"></a>
The RTMP stream details for the standard router input stream, including the application and stream names.
*Required*: No
*Type*: [RtmpPushStreamDetails](aws-properties-mediaconnect-routerinput-rtmppushstreamdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
