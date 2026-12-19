---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-mediaconnect-routerinput-mergerouterinputstreamdetails.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::MediaConnect::RouterInput MergeRouterInputStreamDetails

Configuration details for a merge router input that combines two input sources.

## Syntax
<a name="aws-properties-mediaconnect-routerinput-mergerouterinputstreamdetails-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-mediaconnect-routerinput-mergerouterinputstreamdetails-syntax.json"></a>

```json
{
  "[SourceIndexOneStreamDetails](#cfn-mediaconnect-routerinput-mergerouterinputstreamdetails-sourceindexonestreamdetails)" : {{MergeRouterInputIndexedStreamDetails}},
  "[SourceIndexZeroStreamDetails](#cfn-mediaconnect-routerinput-mergerouterinputstreamdetails-sourceindexzerostreamdetails)" : {{MergeRouterInputIndexedStreamDetails}}
}
```

### YAML
<a name="aws-properties-mediaconnect-routerinput-mergerouterinputstreamdetails-syntax.yaml"></a>

```yaml
  [SourceIndexOneStreamDetails](#cfn-mediaconnect-routerinput-mergerouterinputstreamdetails-sourceindexonestreamdetails): {{
    MergeRouterInputIndexedStreamDetails}}
  [SourceIndexZeroStreamDetails](#cfn-mediaconnect-routerinput-mergerouterinputstreamdetails-sourceindexzerostreamdetails): {{
    MergeRouterInputIndexedStreamDetails}}
```

## Properties
<a name="aws-properties-mediaconnect-routerinput-mergerouterinputstreamdetails-properties"></a>

`SourceIndexOneStreamDetails`  <a name="cfn-mediaconnect-routerinput-mergerouterinputstreamdetails-sourceindexonestreamdetails"></a>
Configuration details for the second source (index 1) in the merge setup.
*Required*: Yes
*Type*: [MergeRouterInputIndexedStreamDetails](aws-properties-mediaconnect-routerinput-mergerouterinputindexedstreamdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`SourceIndexZeroStreamDetails`  <a name="cfn-mediaconnect-routerinput-mergerouterinputstreamdetails-sourceindexzerostreamdetails"></a>
Configuration details for the first source (index 0) in the merge setup.
*Required*: Yes
*Type*: [MergeRouterInputIndexedStreamDetails](aws-properties-mediaconnect-routerinput-mergerouterinputindexedstreamdetails.md)
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
