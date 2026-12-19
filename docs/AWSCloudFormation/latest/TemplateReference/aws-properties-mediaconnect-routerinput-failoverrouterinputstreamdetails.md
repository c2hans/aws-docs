---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routerinput-failoverrouterinputstreamdetails.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterInput FailoverRouterInputStreamDetails

Configuration details for a failover router input that can automatically switch between two sources.

## Syntax
<a name="aws-properties-mediaconnect-routerinput-failoverrouterinputstreamdetails-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routerinput-failoverrouterinputstreamdetails-syntax.json"></a>

```json
{
  "[SourceIndexOneStreamDetails](#cfn-mediaconnect-routerinput-failoverrouterinputstreamdetails-sourceindexonestreamdetails)" : {{FailoverRouterInputIndexedStreamDetails}},
  "[SourceIndexZeroStreamDetails](#cfn-mediaconnect-routerinput-failoverrouterinputstreamdetails-sourceindexzerostreamdetails)" : {{FailoverRouterInputIndexedStreamDetails}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routerinput-failoverrouterinputstreamdetails-syntax.yaml"></a>

```yaml
  [SourceIndexOneStreamDetails](#cfn-mediaconnect-routerinput-failoverrouterinputstreamdetails-sourceindexonestreamdetails): {{
    FailoverRouterInputIndexedStreamDetails}}
  [SourceIndexZeroStreamDetails](#cfn-mediaconnect-routerinput-failoverrouterinputstreamdetails-sourceindexzerostreamdetails): {{
    FailoverRouterInputIndexedStreamDetails}}
```

## Properties
<a name="aws-properties-mediaconnect-routerinput-failoverrouterinputstreamdetails-properties"></a>

`SourceIndexOneStreamDetails`  <a name="cfn-mediaconnect-routerinput-failoverrouterinputstreamdetails-sourceindexonestreamdetails"></a>
Configuration details for the secondary source (index 1) in the failover setup.
*Required*: Yes
*Type*: [FailoverRouterInputIndexedStreamDetails](aws-properties-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceIndexZeroStreamDetails`  <a name="cfn-mediaconnect-routerinput-failoverrouterinputstreamdetails-sourceindexzerostreamdetails"></a>
Configuration details for the primary source (index 0) in the failover setup.
*Required*: Yes
*Type*: [FailoverRouterInputIndexedStreamDetails](aws-properties-mediaconnect-routerinput-failoverrouterinputindexedstreamdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
