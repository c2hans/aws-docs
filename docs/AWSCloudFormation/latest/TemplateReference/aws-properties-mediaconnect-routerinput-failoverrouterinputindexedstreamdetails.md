---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterInput FailoverRouterInputIndexedStreamDetails

Configuration details for an indexed stream in a failover router input setup.

## Syntax
<a name="aws-properties-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-syntax.json"></a>

```json
{
  "[RtmpPush](#cfn-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-rtmppush)" : {{RtmpPushStreamDetails}},
  "[SourceIndex](#cfn-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-sourceindex)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-syntax.yaml"></a>

```yaml
  [RtmpPush](#cfn-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-rtmppush): {{
    RtmpPushStreamDetails}}
  [SourceIndex](#cfn-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-sourceindex): {{Integer}}
```

## Properties
<a name="aws-properties-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-properties"></a>

`RtmpPush`  <a name="cfn-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-rtmppush"></a>
The RTMP stream details for this indexed stream, including the application and stream names.
*Required*: No
*Type*: [RtmpPushStreamDetails](aws-properties-mediaconnect-routerinput-rtmppushstreamdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceIndex`  <a name="cfn-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails-sourceindex"></a>
The index number (0 or 1) assigned to this source in the failover configuration.
*Required*: Yes
*Type*: Integer
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
