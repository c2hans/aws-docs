---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-inspectorv2-filter-runtimereachabilityreasonfilter.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::InspectorV2::Filter RuntimeReachabilityReasonFilter

<a name="aws-properties-inspectorv2-filter-runtimereachabilityreasonfilter-description"></a>The `RuntimeReachabilityReasonFilter` property type specifies Property description not available. for an [AWS::InspectorV2::Filter](aws-resource-inspectorv2-filter.md).

## Syntax
<a name="aws-properties-inspectorv2-filter-runtimereachabilityreasonfilter-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-inspectorv2-filter-runtimereachabilityreasonfilter-syntax.json"></a>

```json
{
  "[Comparison](#cfn-inspectorv2-filter-runtimereachabilityreasonfilter-comparison)" : {{String}},
  "[Value](#cfn-inspectorv2-filter-runtimereachabilityreasonfilter-value)" : {{String}}
}
```

### YAML
<a name="aws-properties-inspectorv2-filter-runtimereachabilityreasonfilter-syntax.yaml"></a>

```yaml
  [Comparison](#cfn-inspectorv2-filter-runtimereachabilityreasonfilter-comparison): {{String}}
  [Value](#cfn-inspectorv2-filter-runtimereachabilityreasonfilter-value): {{String}}
```

## Properties
<a name="aws-properties-inspectorv2-filter-runtimereachabilityreasonfilter-properties"></a>

`Comparison`  <a name="cfn-inspectorv2-filter-runtimereachabilityreasonfilter-comparison"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Allowed values*: `EQUALS | NOT_EQUALS`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Value`  <a name="cfn-inspectorv2-filter-runtimereachabilityreasonfilter-value"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Allowed values*: `PACKAGE_IN_DOCKERFILE_WORKLOAD_PATH | PACKAGE_NOT_IN_DOCKERFILE_WORKLOAD_PATH | PROCESS_OBSERVED_IN_EC2_RUNTIME | PROCESS_NOT_OBSERVED_IN_EC2_RUNTIME`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
