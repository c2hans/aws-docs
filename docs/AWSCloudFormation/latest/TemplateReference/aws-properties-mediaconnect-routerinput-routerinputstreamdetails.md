---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routerinput-routerinputstreamdetails.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterInput RouterInputStreamDetails

Configuration details for the router input stream.

## Syntax
<a name="aws-properties-mediaconnect-routerinput-routerinputstreamdetails-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routerinput-routerinputstreamdetails-syntax.json"></a>

```json
{
  "[DestinationEndpoint](#cfn-mediaconnect-routerinput-routerinputstreamdetails-destinationendpoint)" : {{Json}},
  "[Failover](#cfn-mediaconnect-routerinput-routerinputstreamdetails-failover)" : {{FailoverRouterInputStreamDetails}},
  "[MediaConnectFlow](#cfn-mediaconnect-routerinput-routerinputstreamdetails-mediaconnectflow)" : {{Json}},
  "[MediaLiveChannel](#cfn-mediaconnect-routerinput-routerinputstreamdetails-medialivechannel)" : {{Json}},
  "[Merge](#cfn-mediaconnect-routerinput-routerinputstreamdetails-merge)" : {{MergeRouterInputStreamDetails}},
  "[Standard](#cfn-mediaconnect-routerinput-routerinputstreamdetails-standard)" : {{StandardRouterInputStreamDetails}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routerinput-routerinputstreamdetails-syntax.yaml"></a>

```yaml
  [DestinationEndpoint](#cfn-mediaconnect-routerinput-routerinputstreamdetails-destinationendpoint): {{Json}}
  [Failover](#cfn-mediaconnect-routerinput-routerinputstreamdetails-failover): {{
    FailoverRouterInputStreamDetails}}
  [MediaConnectFlow](#cfn-mediaconnect-routerinput-routerinputstreamdetails-mediaconnectflow): {{Json}}
  [MediaLiveChannel](#cfn-mediaconnect-routerinput-routerinputstreamdetails-medialivechannel): {{Json}}
  [Merge](#cfn-mediaconnect-routerinput-routerinputstreamdetails-merge): {{
    MergeRouterInputStreamDetails}}
  [Standard](#cfn-mediaconnect-routerinput-routerinputstreamdetails-standard): {{
    StandardRouterInputStreamDetails}}
```

## Properties
<a name="aws-properties-mediaconnect-routerinput-routerinputstreamdetails-properties"></a>

`DestinationEndpoint`  <a name="cfn-mediaconnect-routerinput-routerinputstreamdetails-destinationendpoint"></a>
Configuration details for a router input stream that is represented by a destination endpoint.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Failover`  <a name="cfn-mediaconnect-routerinput-routerinputstreamdetails-failover"></a>
Configuration details for a failover router input that can automatically switch between two sources.
*Required*: No
*Type*: [FailoverRouterInputStreamDetails](aws-properties-mediaconnect-routerinput-failoverrouterinputstreamdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MediaConnectFlow`  <a name="cfn-mediaconnect-routerinput-routerinputstreamdetails-mediaconnectflow"></a>
Configuration details for a MediaConnect flow when used as a router input source.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`MediaLiveChannel`  <a name="cfn-mediaconnect-routerinput-routerinputstreamdetails-medialivechannel"></a>
Configuration details for a MediaLive channel when used as a router input source.
*Required*: No
*Type*: Json
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Merge`  <a name="cfn-mediaconnect-routerinput-routerinputstreamdetails-merge"></a>
Configuration details for a merge router input that combines two input sources.
*Required*: No
*Type*: [MergeRouterInputStreamDetails](aws-properties-mediaconnect-routerinput-mergerouterinputstreamdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Standard`  <a name="cfn-mediaconnect-routerinput-routerinputstreamdetails-standard"></a>
Configuration details for a standard router input stream type.
*Required*: No
*Type*: [StandardRouterInputStreamDetails](aws-properties-mediaconnect-routerinput-standardrouterinputstreamdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
