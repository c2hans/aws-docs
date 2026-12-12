---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-inspectorv2-filter-runtimereachabilityfilter.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::InspectorV2::Filter RuntimeReachabilityFilter

<a name="aws-properties-inspectorv2-filter-runtimereachabilityfilter-description"></a>The `RuntimeReachabilityFilter` property type specifies Property description not available. for an [AWS::InspectorV2::Filter](aws-resource-inspectorv2-filter.md).

## Syntax
<a name="aws-properties-inspectorv2-filter-runtimereachabilityfilter-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-inspectorv2-filter-runtimereachabilityfilter-syntax.json"></a>

```json
{
  "[Comparison](#cfn-inspectorv2-filter-runtimereachabilityfilter-comparison)" : {{String}},
  "[Value](#cfn-inspectorv2-filter-runtimereachabilityfilter-value)" : {{String}}
}
```

### YAML
<a name="aws-properties-inspectorv2-filter-runtimereachabilityfilter-syntax.yaml"></a>

```yaml
  [Comparison](#cfn-inspectorv2-filter-runtimereachabilityfilter-comparison): {{String}}
  [Value](#cfn-inspectorv2-filter-runtimereachabilityfilter-value): {{String}}
```

## Properties
<a name="aws-properties-inspectorv2-filter-runtimereachabilityfilter-properties"></a>

`Comparison`  <a name="cfn-inspectorv2-filter-runtimereachabilityfilter-comparison"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Allowed values*: `EQUALS | NOT_EQUALS`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Value`  <a name="cfn-inspectorv2-filter-runtimereachabilityfilter-value"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Allowed values*: `REACHABLE | NOT_REACHABLE | UNKNOWN`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
