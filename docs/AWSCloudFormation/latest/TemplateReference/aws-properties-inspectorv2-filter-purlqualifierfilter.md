---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-inspectorv2-filter-purlqualifierfilter.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::InspectorV2::Filter PurlQualifierFilter

<a name="aws-properties-inspectorv2-filter-purlqualifierfilter-description"></a>The `PurlQualifierFilter` property type specifies Property description not available. for an [AWS::InspectorV2::Filter](aws-resource-inspectorv2-filter.md).

## Syntax
<a name="aws-properties-inspectorv2-filter-purlqualifierfilter-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-inspectorv2-filter-purlqualifierfilter-syntax.json"></a>

```json
{
  "[Comparison](#cfn-inspectorv2-filter-purlqualifierfilter-comparison)" : {{String}},
  "[Key](#cfn-inspectorv2-filter-purlqualifierfilter-key)" : {{String}},
  "[Value](#cfn-inspectorv2-filter-purlqualifierfilter-value)" : {{String}}
}
```

### YAML
<a name="aws-properties-inspectorv2-filter-purlqualifierfilter-syntax.yaml"></a>

```yaml
  [Comparison](#cfn-inspectorv2-filter-purlqualifierfilter-comparison): {{String}}
  [Key](#cfn-inspectorv2-filter-purlqualifierfilter-key): {{String}}
  [Value](#cfn-inspectorv2-filter-purlqualifierfilter-value): {{String}}
```

## Properties
<a name="aws-properties-inspectorv2-filter-purlqualifierfilter-properties"></a>

`Comparison`  <a name="cfn-inspectorv2-filter-purlqualifierfilter-comparison"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Allowed values*: `EQUALS`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Key`  <a name="cfn-inspectorv2-filter-purlqualifierfilter-key"></a>
Property description not available.
*Required*: Yes
*Type*: String
*Allowed values*: `arch | collector | dev_dependency | distro | epoch | go_toolchain | hardened | private | rust_toolchain | scope | skip_chromium_download | source | stream | transitive_dependency | unresolved | vendor`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`Value`  <a name="cfn-inspectorv2-filter-purlqualifierfilter-value"></a>
Property description not available.
*Required*: No
*Type*: String
*Minimum*: `0`
*Maximum*: `256`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
